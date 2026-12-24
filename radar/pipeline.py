"""Candidate pipeline: verify, classify, score, dedupe, store, alert."""
from __future__ import annotations

import json
import os
import re

from . import store
from .classify import (
    classify_experience, classify_job_type, classify_location, classify_sponsorship, classify_tech,
    extract_salary, extract_technologies,
)
from .extract import detect_platform_from_url, extract_job, is_aggregator
from .score import compute_score, is_strong_alert, rank_tier
from .util import (
    domain_of, http_fetch, iso, load_json, lower_norm, md_escape, norm_space, now_utc,
    parse_iso, slug, truncate,
)


SCRAPED_AGGREGATOR_RE = re.compile(
    r"\b(?:is a job radar|job radar,? not a recruiter|we track this posting from (?:their|the) own careers page|"
    r"never handle applications or cvs?|this is an aggregated job|aggregated from (?:other|company) (?:job )?(?:boards|sites)|"
    r"posted on behalf of (?:multiple|various) employers)\b",
    re.I,
)


def _clean_company(name: str | None) -> str:
    import html
    return norm_space(html.unescape(name or ""))


def _posted_info(raw: dict, cand: dict | None = None) -> tuple[str | None, bool, str, bool]:
    """Return (posted_at, approx, posted_date, posted_unknown).

    A missing posting date stays unknown. Never invent today's date for it.
    """
    posted_raw = raw.get("posted_at")
    d = parse_iso(posted_raw)
    approx = bool(raw.get("posted_approx"))
    if d is None and cand and cand.get("posted_hint"):
        d = parse_iso(cand.get("posted_hint"))
        approx = True
    if d is None:
        return None, True, "Unknown", True
    s = str(posted_raw or cand.get("posted_hint") or "")
    if "T" not in s and ":" not in s:
        approx = True
    return iso(d), approx, d.strftime("%Y-%m-%d"), False


def _record_from_raw(raw: dict, cand: dict, db: dict, profile: dict, companies_registry: dict, settings: dict) -> tuple[dict, list[str]]:
    """Build a full record and return (record, rejection_codes)."""
    reasons: list[str] = []
    company = _clean_company(raw.get("company") or cand.get("company") or "")
    title = norm_space(raw.get("title") or cand.get("title") or "").replace("\u2014", "-").replace("\u2013", "-")
    location = norm_space(raw.get("location") or cand.get("location") or "").replace("\u2014", "-").replace("\u2013", "-")
    description = raw.get("description") or ""
    discovery_url = raw.get("discovery_url") or cand.get("url") or ""
    discovery_platform = raw.get("discovery_platform") or cand.get("source_platform") or ""
    original_url = raw.get("original_url") or cand.get("url") or ""
    apply_url = raw.get("apply_url") or original_url
    source_platform = raw.get("source_platform") or (detect_platform_from_url(original_url) if original_url else "")
    if not source_platform and "linkedin" in original_url:
        source_platform = "LinkedIn"

    # Location
    loc = classify_location(location, description, title)
    # Tech
    tech = classify_tech(title, description)
    # Experience
    exp = classify_experience(title, description)
    # Sponsorship
    sp = classify_sponsorship(description)
    # Job type and salary
    job_type = classify_job_type(title, description, raw.get("employment_type", ""))
    salary = raw.get("salary") or extract_salary(description)
    posted_at, posted_approx, posted_date, posted_unknown = _posted_info(raw, cand)
    closing_raw = raw.get("closing_date")
    closing_d = parse_iso(closing_raw)
    closing_date = closing_d.strftime("%Y-%m-%d") if closing_d else None
    now = now_utc()
    if closing_d and closing_d < now:
        reasons.append(f"closing_date_passed:{closing_date}")
    if raw.get("closed_signal"):
        reasons.append("page_closed_signal")

    if SCRAPED_AGGREGATOR_RE.search(f"{title}\n{description}"):
        reasons.append("scraped_aggregator_posting")
    if not loc.get("valid"):
        reasons.append(loc.get("reason") or "location_not_ireland")
    if not tech.get("is_tech"):
        reasons.append("not_technology_role")
    if not exp.get("eligible"):
        reasons.append("experience_too_senior")

    technologies = tech.get("technologies") or extract_technologies(f"{title}\n{description}")
    req = store.req_ids({"title": title, "description": description, "req_ids": raw.get("req_ids") or []})
    canonical_id = raw.get("canonical_id")
    record = {
        "id": "",
        "dedupe_key": "",
        "company": store.canonical_company_name(company, companies_registry) if company else (cand.get("company") or "Unknown employer"),
        "company_raw": company,
        "title": title or norm_space(cand.get("title")),
        "location": location or (cand.get("location") or ""),
        "city": loc.get("city", ""),
        "location_class": loc,
        "work_arrangement": loc.get("arrangement", "Unknown"),
        "experience_requirement": exp.get("experience_requirement", "Not stated"),
        "min_years": exp.get("min_years"),
        "max_years": exp.get("max_years"),
        "entry_level": exp.get("entry_level"),
        "exact_entry": bool(exp.get("exact_entry")),
        "graduate_friendly": bool(exp.get("graduate_friendly")),
        "is_intern": bool(exp.get("is_intern")),
        "is_graduate": bool(exp.get("is_graduate")),
        "experience_reasons": exp.get("reasons", []),
        "year_evidence": exp.get("year_evidence", ""),
        "eligibility_notes": exp.get("eligibility_notes", []),
        "caveats": [str(x) for x in (cand.get("caveats") or []) if x],
        "arm": cand.get("arm") or "",
        "job_type": job_type,
        "employment_type": raw.get("employment_type", ""),
        "posted_at": posted_at,
        "posted_date": posted_date,
        "posted_approx": posted_approx,
        "posted_unknown": posted_unknown,
        "closing_date": closing_date,
        "salary": salary,
        "technologies": technologies,
        "skills": technologies,
        "technical_relevance": tech.get("relevance", 0.0),
        "is_tech": bool(tech.get("is_tech")),
        "tech_reason": tech.get("reason", ""),
        "sponsorship": sp["sponsorship"],
        "sponsorship_evidence": sp["sponsorship_evidence"],
        "work_authorisation": sp["work_authorisation"],
        "source_platform": source_platform or "Company career page",
        "discovery_platform": discovery_platform,
        "original_url": original_url,
        "apply_url": apply_url,
        "ats_url": raw.get("ats_url") or original_url,
        "discovery_url": discovery_url,
        "canonical_id": canonical_id,
        "needs_original": is_aggregator(original_url),
        "req_ids": req,
        "verification_timestamp": iso(now),
        "verified": not any(x in ("page_closed_signal",) or x.startswith("closing_date_passed") for x in reasons) and bool(title),
        "verification": {
            "http_status": raw.get("http_status"),
            "fetch_url": raw.get("fetch_url"),
            "extraction": (raw.get("raw_meta") or {}).get("source", ""),
            "resolved_from": raw.get("resolved_from"),
            "checked_at": iso(now),
            "has_description": len(description) >= 40,
        },
        "status": "verified",
        "rejection_reasons": reasons,
        "rejection_codes": reasons,
        "first_seen": iso(now),
        "last_seen": iso(now),
        "last_verified_at": iso(now),
        "description_excerpt": truncate(description.replace("\u2014", "-").replace("\u2013", "-"), 1200),
        "aliases": {"titles": [cand.get("title")] if cand.get("title") and cand.get("title") != title else [], "urls": [], "sources": []},
        "change_log": [],
    }
    if not company:
        record["company"] = cand.get("company") or ""
    if (raw.get("raw_meta") or {}).get("source") == "linkedin-html":
        record["location_class"] = loc
        record["work_arrangement"] = loc.get("arrangement", "Onsite")
    if not title:
        reasons.append("missing_title")
    if len(description) < 40:
        reasons.append("description_missing_or_too_short")
    # Mark verified only when basic data is present and page is open.
    record["verified"] = not any(x in ("page_closed_signal", "missing_title", "description_missing_or_too_short") or x.startswith("closing_date_passed") for x in reasons)
    return record, reasons


def _alert(record: dict, root: str, settings: dict, outcome_label: str = "NEW") -> None:
    line = (f"[{outcome_label}] {record.get('company')} | {record.get('title')} | {record.get('location')} | "
            f"score {record.get('match_score')} | {record.get('posted_at')} | {record.get('original_url')}")
    reports = os.path.join(root, "reports")
    os.makedirs(reports, exist_ok=True)
    with open(os.path.join(reports, "alerts.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "at": iso(), "company": record.get("company"), "title": record.get("title"),
            "location": record.get("location"), "score": record.get("match_score"),
            "rank_tier": record.get("rank_tier"), "posted_at": record.get("posted_at"),
            "url": record.get("original_url"), "sponsorship": record.get("sponsorship"),
            "experience": record.get("experience_requirement"),
        }, ensure_ascii=False) + "\n")
    print("\n" + "!" * 78)
    print("  ALERT: strong new technology job for Pre")
    print("  " + line)
    print("  Experience: " + str(record.get("experience_requirement")) + " | Sponsorship: " + str(record.get("sponsorship")))
    if record.get("eligibility_notes"):
        print("  Check eligibility: " + "; ".join(record["eligibility_notes"]))
    print("!" * 78 + "\n")
    webhook = os.environ.get("RADAR_ALERT_WEBHOOK", "").strip()
    if webhook:
        try:
            payload = json.dumps({"text": line, "job": {
                "company": record.get("company"), "title": record.get("title"),
                "location": record.get("location"), "url": record.get("original_url"),
                "score": record.get("match_score"), "experience": record.get("experience_requirement"),
                "sponsorship": record.get("sponsorship"),
            }}).encode("utf-8")
            http_fetch(webhook, method="POST", data=payload, headers={"Content-Type": "application/json"}, timeout=10, retries=0)
        except Exception:
            pass


def process_candidate(db: dict, cand: dict, root: str, profile: dict, companies_registry: dict, settings: dict, raw_override: dict | None = None) -> dict:
    """Run one candidate through fetch, verify, classify, score, dedupe and store.

    raw_override lets a caller pass a page snapshot that was verified by another
    reader (for example read_url on a board that blocks this VM). It still goes
    through every filter, score, dedupe and alert rule.
    """
    url = norm_space(cand.get("url") or cand.get("original_url") or cand.get("link") or "")
    if not url:
        return {"outcome": "fetch_failed", "reasons": ["missing_url"], "record": None}
    stats_section = "query_stats" if cand.get("query_id") else "source_stats"
    stats_key = cand.get("query_id") or cand.get("source_id") or "manual-submit"
    source_id = cand.get("source_id") or stats_key

    arm = cand.get("arm") or ""

    def count(outcome: dict) -> None:
        store.record_stat(db, stats_section, stats_key, outcome)
        if cand.get("query_id") and source_id:
            store.record_stat(db, "source_stats", source_id, outcome)
        if arm:
            store.record_stat(db, "arm_stats", arm, outcome)
        else:
            rec_arm = (outcome.get("record") or {}).get("arm")
            if rec_arm:
                store.record_stat(db, "arm_stats", rec_arm, outcome)
    base_record = {"company": cand.get("company", ""), "title": cand.get("title", ""),
                   "location": cand.get("location", ""), "source_platform": cand.get("source_platform", ""),
                   "arm": cand.get("arm") or ""}
    # Seed pre-check by URL avoids refetching jobs already known before this repo.
    seed_url_keys = [store.norm_url(url)]
    seed = db.get("seed", {})
    if any(u and u in seed.get("urls", {}) for u in seed_url_keys):
        outcome = {"outcome": "seed_known", "reasons": ["seed_url"], "record": base_record, "job_id": None}
        count(outcome)
        db.setdefault("submissions", []).append({"at": iso(), "input": cand, "outcome": "seed_known", "reasons": ["seed_url"]})
        return outcome

    raw = raw_override if raw_override is not None else extract_job(url, hints={
        "company": cand.get("company", ""), "title": cand.get("title", ""),
        "location": cand.get("location", ""), "discovery_url": url,
        "source_platform": cand.get("source_platform") or "",
    }, companies_registry=companies_registry)

    if not raw.get("ok"):
        status = raw.get("http_status", 0)
        outcome = {"outcome": "unverified" if status == 403 or status == 429 else "fetch_failed",
                   "reasons": [raw.get("error") or f"HTTP {status}"], "record": base_record,
                   "http_status": status, "url": url}
        count(outcome)
        db.setdefault("submissions", []).append({"at": iso(), "input": cand, "outcome": outcome["outcome"], "reasons": outcome["reasons"], "url": url})
        return outcome

    record, reasons = _record_from_raw(raw, cand, db, profile, companies_registry, settings)
    record["source_id"] = source_id
    record["query_id"] = cand.get("query_id")
    record["arm"] = cand.get("arm") or record.get("arm") or ""

    # Verification failures and rejections
    if not record.get("verified"):
        # Closed or expired postings are rejected, not stored as live jobs.
        rec_status = "rejected"
        record["status"] = rec_status
        record["rejection_codes"] = reasons or ["unverified"]
        record["rejection_reasons"] = reasons or ["unverified"]
        record["first_seen"] = iso()
        record["last_seen"] = iso()
        record["is_tech"] = record.get("is_tech", False)
        record["entry_level"] = record.get("entry_level", False)
        record["_dedupe_keys"] = store.dedupe_keys(record)
        dup = store.find_rejected_duplicate(db, record)
        if dup:
            outcome = {"outcome": "duplicate_rejected", "reasons": ["duplicate_rejected"], "record": record, "job_id": dup}
            count(outcome)
            db["submissions"].append({"at": iso(), "input": cand, "outcome": "duplicate_rejected", "reasons": ["duplicate_rejected"], "job_id": dup})
            return outcome
        primary = next((k for k in record["_dedupe_keys"] if k.startswith(("ctc:", "ct:", "canon:", "url:"))), url)
        rid = store.make_job_id(primary)
        record["id"] = rid
        record["dedupe_key"] = primary
        db["rejected"][rid] = record
        outcome = {"outcome": "rejected", "reasons": record["rejection_codes"], "record": record, "job_id": rid}
        count(outcome)
        db["submissions"].append({"at": iso(), "input": cand, "outcome": "rejected", "reasons": record["rejection_codes"], "job_id": rid, "company": record.get("company"), "title": record.get("title")})
        # Discover employer even from rejected jobs, unless the posting is a scraped aggregator entry.
        if record.get("company") and record["company"] != "Unknown employer" and "scraped_aggregator_posting" not in reasons:
            store_company_discovery(db, root, record["company"], record.get("original_url", url), record.get("discovery_platform") or record.get("source_platform"), companies_registry)
        return outcome

    # Not a tech role, not Irish, too senior or a scraped aggregator repost: reject as false positive.
    hard_reject = [r for r in reasons if r in ("location_not_ireland", "not_technology_role", "experience_too_senior", "scraped_aggregator_posting")]
    if hard_reject:
        record["status"] = "rejected"
        record["rejection_codes"] = reasons
        record["rejection_reasons"] = reasons
        record["_dedupe_keys"] = store.dedupe_keys(record)
        dup = store.find_rejected_duplicate(db, record)
        if dup:
            outcome = {"outcome": "duplicate_rejected", "reasons": ["duplicate_rejected"], "record": record, "job_id": dup, "rejection_codes": reasons}
            count(outcome)
            db["submissions"].append({"at": iso(), "input": cand, "outcome": "duplicate_rejected", "reasons": ["duplicate_rejected"], "job_id": dup})
            return outcome
        primary = next((k for k in record["_dedupe_keys"] if k.startswith(("ctc:", "ct:", "canon:", "url:"))), url)
        rid = store.make_job_id(primary)
        record["id"] = rid
        record["dedupe_key"] = primary
        record.pop("description", None)  # keep rejected records compact
        db["rejected"][rid] = record
        outcome = {"outcome": "rejected", "reasons": reasons, "record": record, "job_id": rid}
        count(outcome)
        db["submissions"].append({"at": iso(), "input": cand, "outcome": "rejected", "reasons": reasons, "job_id": rid, "company": record.get("company"), "title": record.get("title")})
        if record.get("company") and record["company"] != "Unknown employer" and "scraped_aggregator_posting" not in reasons:
            store_company_discovery(db, root, record["company"], record.get("original_url", url), record.get("discovery_platform") or record.get("source_platform"), companies_registry)
        return outcome

    # Score.
    scoring = compute_score(record, companies_registry, profile)
    record.update(scoring)
    record["rank_tier"] = rank_tier(record)
    record.pop("weights", None)

    # Dedupe against verified jobs.
    dup_id, dup_reason = store.find_duplicate(db, record)
    if dup_id:
        existing = db["jobs"][dup_id]
        changes = store.merge_into_existing(existing, record, companies_registry)
        # Recompute score after merge (date/title may improve).
        existing.update(compute_score(existing, companies_registry, profile))
        existing["rank_tier"] = rank_tier(existing)
        existing["_dedupe_keys"] = store.dedupe_keys(existing)
        existing["verified"] = True
        existing["status"] = "verified"
        record_for_stats = existing
        outcome = {"outcome": "duplicate", "reasons": [f"duplicate:{dup_reason}"], "job_id": dup_id,
                   "record": record_for_stats, "changes": changes, "duplicate_of": dup_id}
        count(outcome)
        db["submissions"].append({"at": iso(), "input": cand, "outcome": "duplicate", "reasons": [f"duplicate:{dup_reason}"],
                                  "job_id": dup_id, "company": existing.get("company"), "title": existing.get("title"), "changes": changes})
        if changes:
            # Meaningful change on an existing job: surface but never call it new.
            outcome["outcome"] = "updated"
            _alert(existing, root, settings, outcome_label="UPDATED")
        return outcome

    # Dedupe against the 349-role seed database.
    keys = store.dedupe_keys(record)
    key_list = [k for k in keys if not k.startswith("url:")]
    for k in list(keys):
        if k.startswith("url:"):
            key_list.append("url:" + k[4:])
    seed_match = store.find_seed_match(db, record)
    # Stable primary key: company+title+city (or first available).
    primary = next((k for k in keys if k.startswith("ctc:")), next(iter(keys), url))
    record["dedupe_key"] = primary
    record["id"] = store.make_job_id(primary)
    record["_dedupe_keys"] = keys
    record["first_seen"] = iso()
    record["last_seen"] = iso()
    record["is_seed"] = bool(seed_match)
    record["seed_match"] = seed_match
    record["alerted"] = bool(seed_match)
    record["status"] = "verified"
    record["verified"] = True

    db["jobs"][record["id"]] = record
    if seed_match:
        outcome = {"outcome": "seed_known", "reasons": [f"already seen in seed: {seed_match}"], "job_id": record["id"], "record": record}
        count(outcome)
        db["submissions"].append({"at": iso(), "input": cand, "outcome": "seed_known", "reasons": outcome["reasons"], "job_id": record["id"], "company": record.get("company"), "title": record.get("title")})
        return outcome

    outcome = {"outcome": "new_verified", "reasons": [], "job_id": record["id"], "record": record}
    count(outcome)
    db["submissions"].append({"at": iso(), "input": cand, "outcome": "new_verified", "job_id": record["id"], "company": record.get("company"), "title": record.get("title"), "url": url})
    store_company_discovery(db, root, record.get("company", ""), record.get("original_url", url), record.get("discovery_platform") or source_id, companies_registry, record=record)

    # Alert at once for strong new jobs.
    if is_strong_alert(record, float(settings.get("alert_min_score", 0.68))):
        record["alerted"] = True
        db.setdefault("alerts", []).append({"at": iso(), "job_id": record["id"], "company": record.get("company"), "title": record.get("title"), "score": record.get("match_score"), "tier": record.get("rank_tier")})
        _alert(record, root, settings)
        outcome["alert"] = True
    return outcome


def store_company_discovery(db: dict, root: str, company: str, url: str, source: str, companies_registry: dict, record: dict | None = None) -> None:
    """Add a newly discovered employer to the living companies registry."""
    if not company:
        return
    companies_registry = companies_registry if companies_registry is not None else {"companies": []}
    comps = companies_registry.setdefault("companies", [])
    n = store.norm_company(company)
    if not n or len(n) < 2:
        return
    for c in comps:
        names = [c.get("name", "")] + list(c.get("aliases", []))
        if any(store.norm_company(x) == n for x in names if x):
            if record:
                c.setdefault("jobs_seen", 0)
                # Keep registry light: note only.
                c["last_seen_in_jobs"] = iso()[:10]
                if not c.get("locations") and record.get("city"):
                    c["locations"] = [record["city"]]
                elif record.get("city") and record["city"] not in c.get("locations", []):
                    c.setdefault("locations", []).append(record["city"])
            return
    domain = ""
    if url:
        d = domain_of(url)
        # Prefer the employer domain over an ATS domain.
        if not any(x in d for x in ("greenhouse", "lever", "ashbyhq", "smartrecruiters", "myworkdayjobs", "linkedin", "indeed")):
            domain = d
    entry = {
        "name": company,
        "aliases": [],
        "domain": domain,
        "tier": 3,
        "category": "discovered employer",
        "ats": None,
        "ats_verified": False,
        "careers_url": "",
        "locations": [record.get("city", "")] if record and record.get("city") else [],
        "discovered_at": iso()[:10],
        "discovered_via": source or "pipeline",
        "needs_discovery": True,
        "active": True,
    }
    comps.append(entry)
    db.setdefault("discovered_companies", []).append({"name": company, "at": iso(), "via": source, "domain": domain})
    save_registry = companies_registry.get("_path")
    if save_registry:
        reg = {k: v for k, v in companies_registry.items() if not k.startswith("_")}
        store.save_json(save_registry, reg)


def load_config(root: str) -> tuple[dict, dict, dict, dict]:
    profile = load_json(os.path.join(root, "config", "profile.json"), {}) or {}
    settings = load_json(os.path.join(root, "config", "settings.json"), {}) or {}
    companies = load_json(os.path.join(root, "data", "companies.json"), {"companies": []}) or {"companies": []}
    sources = load_json(os.path.join(root, "data", "sources.json"), {"sources": []}) or {"sources": []}
    companies["_path"] = os.path.join(root, "data", "companies.json")
    sources["_path"] = os.path.join(root, "data", "sources.json")
    return profile, settings, companies, sources
