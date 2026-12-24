"""Discovery adapters: LinkedIn guest search, employer ATS watchlists, registry tuning."""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import time
import urllib.parse

from . import store
from .extract import is_aggregator
from .pipeline import process_candidate
from .util import http_fetch, http_json, iso, load_json, lower_norm, norm_space, now_utc, save_json

IE_LOCATION_RE = re.compile(
    r"\b(?:ireland|dublin|cork|galway|limerick|waterford|kilkenny|athlone|sligo|mayo|castlebar|"
    r"ballina|kildare|naas|newbridge|meath|navan|drogheda|dundalk|wicklow|bray|clare|ennis|shannon|"
    r"kerry|tralee|killarney|donegal|letterkenny|tipperary|clonmel|nenagh|thurles|laois|portlaoise|"
    r"westmeath|mullingar|offaly|tullamore|longford|roscommon|leitrim|cavan|monaghan|carlow|wexford|louth)\b",
    re.I,
)
ENTRY_HINT_RE = re.compile(
    r"\b(?:graduate|new grad(?:uate)?|grad\b|intern(?:ship)?|placement|trainee|apprentice|junior|jr\.?|"
    r"entry[- ]level|early career|emerging talent|engineer\s*(?:i|1)\b|developer\s*(?:i|1)\b|"
    r"associate\s+(?:software|data|engineer|developer|ai|cloud|devops|security|qa|test|technical|it|solutions|applications?|technology|digital|systems?)|"
    r"software engineering associate|technology associate|it associate|summer analyst|spring insight)\b",
    re.I,
)
SENIOR_HINT_RE = re.compile(r"\b(?:senior|sr\.?|lead|principal|staff|manager|director|head|vp|chief|architect|engineer\s*(?:ii|iii|2|3)\b)\b", re.I)


# ---------------------------------------------------------------------------
# LinkedIn guest search adapter
# ---------------------------------------------------------------------------
def parse_linkedin_cards(html_text: str) -> list[dict]:
    cards = []
    blocks = re.findall(r"<li[^>]*>(.*?)</li>", html_text or "", re.S)
    for block in blocks:
        href = re.search(r'href="(https?://[^"]*linkedin\.com/jobs/view/[^"]+)"', block)
        if not href:
            href = re.search(r'href="([^"]*jobs/view/[^"]+)"', block)
        if not href:
            continue
        url = html.unescape(href.group(1)).split("?")[0]
        t = re.search(r'base-search-card__title[^>]*>\s*(.*?)\s*</h3>', block, re.S)
        co = re.search(r'base-search-card__subtitle[^>]*>(.*?)</h4>', block, re.S)
        loc = re.search(r'job-search-card__location[^>]*>\s*(.*?)\s*</span>', block, re.S)
        dtm = re.search(r'datetime="([^"]+)"', block)
        title = norm_space(html_to_text_simple(t.group(1))) if t else ""
        company = norm_space(html_to_text_simple(co.group(1))) if co else ""
        location = norm_space(html_to_text_simple(loc.group(1))) if loc else ""
        if not title:
            continue
        cards.append({"url": url, "title": title, "company": company, "location": location,
                      "posted_hint": dtm.group(1) if dtm else None})
    return cards


def html_to_text_simple(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    return html.unescape(norm_space(s))


def linkedin_search_url(keyword: str, location: str, window_hours: int, start: int = 0) -> str:
    params = {
        "keywords": keyword,
        "location": location or "Ireland",
        "f_TPR": f"r{int(window_hours * 3600)}",
        "start": str(start),
    }
    return "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?" + urllib.parse.urlencode(params)


def _query_due(q: dict, db: dict, settings: dict) -> bool:
    if not q.get("enabled", True) or q.get("status") == "retired":
        return False
    stats = db.get("query_stats", {}).get(q["id"], {})
    last = stats.get("last_run")
    if q.get("status") == "low_priority":
        interval = q.get("interval_hours") or settings.get("low_priority_interval_hours", 24)
        if last:
            from .util import parse_iso
            d = parse_iso(last)
            if d and (now_utc() - d).total_seconds() < interval * 3600:
                return False
    return True


def sweep_linkedin(db: dict, root: str, profile: dict, settings: dict, companies_registry: dict,
                   queries_reg: dict, query_ids: list[str] | None = None, window_hours: float | None = None,
                   max_results: int = 5, max_queries: int | None = None, sleep_s: float | None = None,
                   log=print) -> dict:
    queries = [q for q in queries_reg.get("queries", []) if q.get("adapter") == "linkedin-guest"]
    if query_ids:
        want = set(query_ids)
        queries = [q for q in queries if q["id"] in want or q.get("group") in want]
    else:
        queries = [q for q in queries if _query_due(q, db, settings)]
    if max_queries:
        queries = queries[:max_queries]
    windows = [float(window_hours)] if window_hours else [float(x) for x in settings.get("freshness_windows_hours", [2, 12, 24])]
    sleep_s = float(settings.get("request_delay_seconds", 0.6) if sleep_s is None else sleep_s)
    run = {
        "id": "run-" + now_utc().strftime("%Y%m%d%H%M%S") + "-li",
        "type": "linkedin-sweep", "started_at": iso(), "finished_at": None,
        "queries": [], "windows": windows, "found": 0, "valid": 0, "new": 0, "duplicates": 0,
        "rejected": 0, "unverified": 0, "errors": [], "outcomes": [], "source_ids": ["linkedin-guest"],
    }
    total_new = 0
    for q in queries:
        qid = q["id"]
        stats = db["query_stats"].setdefault(qid, {})
        stats.setdefault("runs", 0)
        stats["runs"] += 1
        stats["last_run"] = iso()
        run["queries"].append(qid)
        q_found = 0
        q_new = 0
        q_valid = 0
        used_window = None
        cards_all: list[dict] = []
        for w in windows:
            url = linkedin_search_url(q["query"], q.get("location", "Ireland"), w)
            r = http_fetch(url, headers={"Accept": "text/html"}, timeout=25)
            stats["last_window_hours"] = w
            if not r["ok"]:
                run["errors"].append({"query": qid, "stage": "search", "error": r["error"] or str(r["status"])})
                if r["status"] in (429, 999):
                    time.sleep(2.5)
                break
            cards = parse_linkedin_cards(r["text"])
            if cards:
                cards_all = cards[:max_results]
                used_window = w
                break
            stats["empty_windows"] = stats.get("empty_windows", 0) + 1
        if not cards_all:
            run["outcomes"].append({"query": qid, "found": 0, "window_hours": None})
            continue
        q["stats_last"] = {"at": iso(), "cards": len(cards_all), "window_hours": used_window}
        for card in cards_all:
            cand = {
                "url": card["url"], "company": card["company"], "title": card["title"],
                "location": card["location"], "source_id": "linkedin-guest", "query_id": qid,
                "source_platform": "LinkedIn", "posted_hint": card.get("posted_hint"),
                "discovered_via": f"linkedin-guest:{q['query']}",
            }
            outcome = process_candidate(db, cand, root, profile, companies_registry, settings)
            q_found += 1
            o = outcome.get("outcome")
            if o == "new_verified":
                q_new += 1
                total_new += 1
                run["new"] += 1
                run["valid"] += 1
            elif o in ("duplicate", "duplicate_rejected", "updated", "seed_known"):
                if o != "duplicate_rejected":
                    q_valid += 1
                    run["valid"] += 1
                if o in ("duplicate", "duplicate_rejected"):
                    run["duplicates"] += 1
            elif o in ("rejected", "expired"):
                run["rejected"] += 1
            else:
                run["unverified"] += 1
            run["outcomes"].append({"query": qid, "url": card["url"], "outcome": o, "job_id": outcome.get("job_id"), "company": card["company"], "title": card["title"], "reasons": outcome.get("reasons", [])[:3]})
            if sleep_s:
                time.sleep(sleep_s)
        run["found"] += q_found
        log(f"  query {qid}: {q_found} cards (window {used_window}h), new {q_new}")
    run["finished_at"] = iso()
    db["runs"].append(run)
    tune(db, root, queries_reg, companies_registry, settings)
    return run


# ---------------------------------------------------------------------------
# Employer ATS watchlist
# ---------------------------------------------------------------------------
def _watch_greenhouse(company: dict, include_all_tech: bool) -> list[dict]:
    ats = company["ats"]; token = ats["token"]
    r = http_json(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs", timeout=30)
    if not r["ok"]:
        raise RuntimeError(f"Greenhouse {token}: HTTP {r['status']} {r['error']}")
    out = []
    for j in json.loads(r["text"]).get("jobs", []):
        loc = (j.get("location") or {}).get("name") or ""
        if not IE_LOCATION_RE.search(loc):
            continue
        title = j.get("title", "")
        if SENIOR_HINT_RE.search(title):
            continue
        if not ENTRY_HINT_RE.search(title) and not include_all_tech:
            continue
        out.append({"company": company["name"], "title": title, "location": loc,
                    "url": f"https://job-boards.greenhouse.io/{token}/jobs/{j['id']}", "posted_hint": j.get("first_published") or j.get("updated_at"),
                    "ats_type": "greenhouse"})
    return out


def _watch_lever(company: dict, include_all_tech: bool) -> list[dict]:
    ats = company["ats"]; token = ats["token"]
    r = http_json(f"https://api.lever.co/v0/postings/{token}?mode=json", timeout=30)
    if not r["ok"]:
        raise RuntimeError(f"Lever {token}: HTTP {r['status']} {r['error']}")
    out = []
    for j in json.loads(r["text"]):
        loc = (j.get("categories") or {}).get("location") or ""
        if not IE_LOCATION_RE.search(loc):
            continue
        title = j.get("text", "")
        if SENIOR_HINT_RE.search(title):
            continue
        if not ENTRY_HINT_RE.search(title) and not include_all_tech:
            continue
        out.append({"company": company["name"], "title": title, "location": loc, "url": j.get("hostedUrl"),
                    "posted_hint": j.get("createdAt"), "ats_type": "lever"})
    return out


def _watch_ashby(company: dict, include_all_tech: bool) -> list[dict]:
    ats = company["ats"]; token = ats["token"]
    r = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{token}", timeout=30)
    if not r["ok"]:
        raise RuntimeError(f"Ashby {token}: HTTP {r['status']} {r['error']}")
    out = []
    for j in json.loads(r["text"]).get("jobs", []):
        loc = j.get("location") or ""
        if not IE_LOCATION_RE.search(loc):
            continue
        title = j.get("title", "")
        if SENIOR_HINT_RE.search(title):
            continue
        if not ENTRY_HINT_RE.search(title) and not include_all_tech:
            continue
        out.append({"company": company["name"], "title": title, "location": loc, "url": j.get("jobUrl"),
                    "posted_hint": j.get("publishedAt"), "ats_type": "ashby"})
    return out


def _watch_smartrecruiters(company: dict, include_all_tech: bool) -> list[dict]:
    ats = company["ats"]; token = ats["token"]
    r = http_json(f"https://api.smartrecruiters.com/v1/companies/{token}/postings?country=ie&limit=100", timeout=30)
    if not r["ok"]:
        raise RuntimeError(f"SmartRecruiters {token}: HTTP {r['status']} {r['error']}")
    out = []
    for j in json.loads(r["text"]).get("content", []):
        loc = ", ".join(x for x in [(j.get("location") or {}).get("city"), (j.get("location") or {}).get("country")] if x)
        title = j.get("name", "")
        if SENIOR_HINT_RE.search(title):
            continue
        if not ENTRY_HINT_RE.search(title) and not include_all_tech:
            continue
        out.append({"company": company["name"], "title": title, "location": loc,
                    "url": f"https://jobs.smartrecruiters.com/{token}/{j.get('id')}",
                    "posted_hint": j.get("releasedDate"), "ats_type": "smartrecruiters"})
    return out


def watch_companies(db: dict, root: str, profile: dict, settings: dict, companies_registry: dict,
                    only: list[str] | None = None, include_all_tech: bool = False,
                    max_per_company: int | None = None, sleep_s: float = 0.2, log=print) -> dict:
    max_per_company = int(max_per_company or settings.get("max_jobs_per_company_watch", 8))
    only_norm = {lower_norm(x) for x in only} if only else None
    run = {
        "id": "run-" + now_utc().strftime("%Y%m%d%H%M%S") + "-watch",
        "type": "watch", "started_at": iso(), "finished_at": None, "companies": [],
        "found": 0, "valid": 0, "new": 0, "duplicates": 0, "rejected": 0, "unverified": 0,
        "errors": [], "outcomes": [], "source_ids": [],
    }
    for company in companies_registry.get("companies", []):
        ats = company.get("ats") or {}
        if not company.get("ats_verified") or not ats.get("type") or not company.get("active", True):
            continue
        if only_norm is not None:
            names = {lower_norm(company.get("name")), lower_norm(ats.get("token", ""))} | {lower_norm(a) for a in company.get("aliases", [])}
            if not (names & only_norm):
                continue
        atype = ats["type"]
        try:
            if atype == "greenhouse":
                cands = _watch_greenhouse(company, include_all_tech)
            elif atype == "lever":
                cands = _watch_lever(company, include_all_tech)
            elif atype == "ashby":
                cands = _watch_ashby(company, include_all_tech)
            elif atype == "smartrecruiters":
                cands = _watch_smartrecruiters(company, include_all_tech)
            elif atype == "workday":
                cands = _watch_workday(company, include_all_tech)
            else:
                continue
        except Exception as e:
            run["errors"].append({"company": company.get("name"), "stage": "board", "error": str(e)})
            continue
        cands = cands[:max_per_company]
        run["companies"].append({"company": company.get("name"), "ats": atype, "candidates": len(cands)})
        run["source_ids"].append(atype)
        for c in cands:
            cand = {
                "url": c["url"], "company": c["company"], "title": c["title"], "location": c["location"],
                "source_id": atype, "source_platform": atype.title() if atype != "workday" else "Workday",
                "discovered_via": f"watch:{atype}:{company.get('name')}",
            }
            outcome = process_candidate(db, cand, root, profile, companies_registry, settings)
            o = outcome.get("outcome")
            run["found"] += 1
            if o == "new_verified":
                run["new"] += 1; run["valid"] += 1
            elif o in ("duplicate", "duplicate_rejected", "updated", "seed_known"):
                if o != "duplicate_rejected":
                    run["valid"] += 1
                if o in ("duplicate", "duplicate_rejected"):
                    run["duplicates"] += 1
            elif o in ("rejected", "expired"):
                run["rejected"] += 1
            else:
                run["unverified"] += 1
            run["outcomes"].append({"company": c["company"], "title": c["title"], "url": c["url"], "outcome": o,
                                    "job_id": outcome.get("job_id"), "reasons": outcome.get("reasons", [])[:3]})
            if sleep_s:
                time.sleep(sleep_s)
        log(f"  watch {company.get('name')} ({atype}): {len(cands)} candidates")
    run["finished_at"] = iso()
    db["runs"].append(run)
    tune(db, root, load_json(os.path.join(root, "data", "queries.json"), {"queries": []}), companies_registry, settings)
    return run


def _watch_workday(company: dict, include_all_tech: bool) -> list[dict]:
    ats = company["ats"]
    host = ats["host"]; tenant = ats.get("tenant") or host.split(".")[0]; site = ats["site"]
    out = []
    seen = set()
    for term in ("graduate", "intern", "junior", "associate"):
        payload = {"appliedFacets": {}, "limit": 20, "offset": 0, "searchText": term}
        r = http_json(f"https://{host}/wday/cxs/{tenant}/{site}/jobs", method="POST", payload=payload, timeout=25)
        if not r["ok"]:
            raise RuntimeError(f"Workday {host}: HTTP {r['status']} {r['error']}")
        for p in json.loads(r["text"]).get("jobPostings", []):
            ext = p.get("externalPath", "")
            if not ext or ext in seen:
                continue
            loc = p.get("locationsText", "")
            if not IE_LOCATION_RE.search(loc):
                continue
            title = p.get("title", "")
            if SENIOR_HINT_RE.search(title):
                continue
            if not ENTRY_HINT_RE.search(title) and not include_all_tech:
                continue
            seen.add(ext)
            out.append({"company": company["name"], "title": title, "location": loc,
                        "url": f"https://{host}/{site}{ext}", "posted_hint": p.get("postedOn"), "ats_type": "workday"})
    return out


# ---------------------------------------------------------------------------
# Learning loop: tune query and source registries from measured outcomes
# ---------------------------------------------------------------------------
def tune(db: dict, root: str, queries_reg: dict, companies_registry: dict, settings: dict) -> list[dict]:
    changes: list[dict] = []
    min_runs = int(settings.get("tuning_min_runs", 3))
    min_attempts = int(settings.get("tuning_min_attempts", 6))
    low_precision = float(settings.get("tuning_low_precision", 0.30))
    high_precision = float(settings.get("tuning_high_precision", 0.5))

    queries = queries_reg.get("queries", [])
    by_id = {q["id"]: q for q in queries}
    for qid, s in db.get("query_stats", {}).items():
        q = by_id.get(qid)
        if not q:
            continue
        attempts = s.get("attempts", 0); runs = s.get("runs", 0)
        if attempts < min_attempts or runs < min_runs:
            continue
        precision = s.get("valid", 0) / max(1, attempts)
        new = s.get("new", 0)
        old_status = q.get("status", "active")
        new_status = old_status
        reason = ""
        if precision < low_precision and new == 0:
            new_status = "low_priority"; reason = f"precision {precision:.2f} over {attempts} candidates with 0 new"
        elif precision >= high_precision and new >= 2:
            new_status = "priority"; reason = f"precision {precision:.2f} with {new} new jobs"
        if new_status != old_status:
            q["status"] = new_status
            q["tuned_at"] = iso()
            q["tuning_note"] = reason
            changes.append({"at": iso(), "target": f"query:{qid}", "from": old_status, "to": new_status, "reason": reason})

    sources = (companies_registry or {}).get("sources", [])
    for sid, s in db.get("source_stats", {}).items():
        src = next((x for x in sources if x.get("id") == sid), None)
        if not src:
            continue
        attempts = s.get("attempts", 0)
        if attempts < min_attempts * 3:
            continue
        precision = s.get("valid", 0) / max(1, attempts)
        old_pri = src.get("priority", "normal")
        new_pri = old_pri
        reason = ""
        if precision < low_precision:
            new_pri = "low"; reason = f"valid rate {precision:.2f} over {attempts} candidates; check less often"
        elif precision >= high_precision and s.get("new", 0) >= 2:
            new_pri = "high"; reason = f"valid rate {precision:.2f} with {s.get('new', 0)} new jobs; check every cycle"
        if new_pri != old_pri:
            src["priority"] = new_pri
            src["tuned_at"] = iso()
            src["tuning_note"] = reason
            changes.append({"at": iso(), "target": f"source:{sid}", "from": old_pri, "to": new_pri, "reason": reason})

    if changes:
        db.setdefault("tuning_log", []).extend(changes)
        db.setdefault("insights", []).append({
            "at": iso(), "kind": "tuning",
            "text": "; ".join(f"{c['target']} {c['from']} -> {c['to']} ({c['reason']})" for c in changes),
        })
        # Persist registry changes (strip private _path keys).
        if queries_reg.get("_path"):
            save_json(queries_reg["_path"], {"queries": queries_reg.get("queries", [])})
        if companies_registry and companies_registry.get("_path"):
            save_json(companies_registry["_path"], {k: v for k, v in companies_registry.items() if not k.startswith("_")})
    return changes


def record_experiment(db: dict, name: str, hypothesis: str, result: str, status: str = "done") -> None:
    db.setdefault("experiments", []).append({"at": iso(), "name": name, "hypothesis": hypothesis, "result": result, "status": status})


def add_insight(db: dict, text: str, kind: str = "learning") -> None:
    db.setdefault("insights", []).append({"at": iso(), "kind": kind, "text": text})
