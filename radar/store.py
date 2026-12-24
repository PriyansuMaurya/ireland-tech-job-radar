"""Storage, deduplication, seed import and statistics."""
from __future__ import annotations

import hashlib
import json
import os
import re
import urllib.parse
from difflib import SequenceMatcher

from .util import iso, load_json, lower_norm, norm_space, parse_iso, save_json, slug, truncate

SCHEMA_VERSION = 1


def new_db() -> dict:
    now = iso()
    return {
        "schema_version": SCHEMA_VERSION,
        "meta": {"created_at": now, "updated_at": now, "last_cycle_at": None, "cycles": 0},
        "jobs": {},
        "rejected": {},
        "seed": {"keys": {}, "urls": {}, "count": 0, "imported_at": None, "source_file": None},
        "submissions": [],
        "runs": [],
        "query_stats": {},
        "source_stats": {},
        "alerts": [],
        "arm_stats": {},
        "arm_runs": [],
        "tuning_log": [],
        "experiments": [],
        "insights": [],
    }


def load_db(path: str) -> dict:
    db = load_json(path)
    if not db:
        return new_db()
    base = new_db()
    for k, v in base.items():
        db.setdefault(k, v)
    return db


def save_db(path: str, db: dict) -> None:
    db.setdefault("meta", {})["updated_at"] = iso()
    save_json(path, db)


_LEGAL_SUFFIX_RE = re.compile(
    r"\b(?:limited|ltd\.?|plc\.?|incorporated|inc\.?|llc|llp|corp\.?|corporation|co\.?|company|"
    r"group|holdings|international|ireland|europe|global services|technologies|technology)\b",
    re.I,
)


def norm_company(name: str | None) -> str:
    s = lower_norm(name)
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    s = _LEGAL_SUFFIX_RE.sub(" ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def canonical_company_name(name: str | None, companies_registry: dict | None) -> str:
    display = norm_space(name)
    if not display:
        return "Unknown employer"
    n = norm_company(display)
    for c in (companies_registry or {}).get("companies", []):
        names = [c.get("name", "")] + list(c.get("aliases", []))
        for cand in names:
            if cand and norm_company(cand) == n:
                return c.get("name", display)
    return display


def norm_title(title: str | None) -> str:
    s = lower_norm(title)
    s = re.sub(r"\b(?:r|req|requisition)[- ]?\d{3,}\b", " ", s)
    s = re.sub(r"\((?:[^)]*(?:dublin|cork|galway|limerick|waterford|ireland|remote|hybrid|m/f/d|r-\d+)[^)]*)\)", " ", s)
    s = re.sub(r"\s*[-–,]\s*(?:dublin|cork|galway|limerick|waterford|ireland|remote|hybrid)\b.*$", " ", s)
    s = re.sub(r"\b(?:m/f/d|m/f|f/m/d|remote|hybrid|onsite|on-site)\b", " ", s)
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9+#. ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def norm_url(url: str | None) -> str:
    if not url:
        return ""
    try:
        p = urllib.parse.urlparse(url.strip())
        q = urllib.parse.parse_qsl(p.query)
        q = [(k, v) for k, v in q if k.lower() not in ("utm_source", "utm_medium", "utm_campaign", "trk", "refid", "trackingid", "position", "pagenum")]
        path = p.path.rstrip("/")
        return urllib.parse.urlunparse((p.scheme or "https", p.netloc.lower().replace("www.", ""), path, "", urllib.parse.urlencode(sorted(q)), ""))
    except Exception:
        return url.strip()


def req_ids(record: dict) -> list[str]:
    ids = list(record.get("req_ids") or [])
    text = f"{record.get('title','')} {record.get('description_excerpt','')}"
    ids += re.findall(r"\b(?:R-\d{3,}|JR\d{4,}|REQ-?\d{4,})\b", text)
    out = []
    for x in ids:
        x = str(x).strip().upper()
        if x and re.match(r"^(?=[A-Z0-9_.-]*\d)[A-Z0-9][A-Z0-9_.-]{2,}$", x) and x not in out:
            out.append(x)
    return out[:5]


def dedupe_keys(record: dict) -> dict:
    comp = norm_company(record.get("company"))
    title = norm_title(record.get("title"))
    city = lower_norm((record.get("location_class") or {}).get("city") or record.get("city") or "ireland")
    city = city.replace(" city", "").strip() or "ireland"
    keys = {}
    if comp and title:
        keys[f"ctc:{comp}|{title}|{city}"] = True
        keys[f"ct:{comp}|{title}"] = True
    for rid in req_ids(record):
        if comp:
            keys[f"req:{comp}|{rid}"] = True
    if record.get("canonical_id"):
        keys[f"canon:{record['canonical_id']}"] = True
    for field in ("original_url", "apply_url", "ats_url"):
        u = norm_url(record.get(field))
        if u:
            keys[f"url:{u}"] = True
    return keys


def make_job_id(key: str) -> str:
    return hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]


def _token_set(title: str) -> set[str]:
    stop = {"at", "the", "a", "an", "and", "of", "for", "in", "to", "with", "on", "or"}
    return {t for t in re.split(r"[^a-z0-9+#]+", norm_title(title)) if t and t not in stop}


def _title_similar(a: str, b: str) -> float:
    na, nb = norm_title(a), norm_title(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    ta, tb = _token_set(a), _token_set(b)
    jacc = len(ta & tb) / max(1, len(ta | tb))
    return jacc


def find_duplicate(db: dict, record: dict) -> tuple[str | None, str]:
    keys = dedupe_keys(record)
    jobs = db.get("jobs", {})
    for jid, job in jobs.items():
        jk = job.get("_dedupe_keys") or dedupe_keys(job)
        for k in keys:
            if k in jk:
                return jid, k.split(":", 1)[0]
        # Fuzzy title match for same employer and city (catches punctuation / small title edits).
        if norm_company(job.get("company")) == norm_company(record.get("company")):
            c1 = lower_norm((job.get("location_class") or {}).get("city") or job.get("city"))
            c2 = lower_norm((record.get("location_class") or {}).get("city") or record.get("city"))
            if c1 and c2 and c1 == c2 and _title_similar(job.get("title", ""), record.get("title", "")) >= 0.88:
                return jid, "fuzzy-title"
    return None, ""


def find_rejected_duplicate(db: dict, record: dict) -> str | None:
    keys = dedupe_keys(record)
    for jid, job in db.get("rejected", {}).items():
        jk = job.get("_dedupe_keys") or dedupe_keys(job)
        for k in keys:
            if k in jk:
                return jid
    return None


def find_seed_match(db: dict, record: dict) -> str:
    seed = db.get("seed", {})
    keys = dedupe_keys(record)
    for k in keys:
        if k in seed.get("keys", {}):
            return k
    for field in ("original_url", "apply_url", "ats_url"):
        u = norm_url(record.get(field))
        if u and u in seed.get("urls", {}):
            return f"url:{u}"
    return ""


MERGE_FIELDS = ("company", "title", "location", "work_arrangement", "experience_requirement", "job_type",
                "posted_at", "closing_date", "salary", "sponsorship", "work_authorisation", "original_url",
                "apply_url", "ats_url", "source_platform", "canonical_id")


def meaningful_changes(old: dict, new: dict) -> list[str]:
    changes = []
    for f in ("salary", "closing_date", "work_arrangement", "posted_at", "location"):
        ov, nv = old.get(f), new.get(f)
        if (not ov or ov in ("Unknown", "Onsite")) and nv and nv not in ("Unknown",):
            if f == "work_arrangement" and ov == "Onsite" and nv in ("Onsite",):
                continue
            if f == "posted_at" and old.get("posted_approx") and not new.get("posted_approx"):
                changes.append("posting date confirmed")
            elif ov != nv:
                changes.append(f"{f} added: {nv}")
    if old.get("status") == "expired" and new.get("status") == "verified":
        changes.append("reopened")
    return changes


def merge_into_existing(existing: dict, record: dict, companies_registry: dict | None) -> list[str]:
    """Merge a duplicate into the canonical existing record. Prefer original ATS data over aggregator data."""
    changes = meaningful_changes(existing, record)
    old_platform = existing.get("source_platform", "")
    new_is_original = bool(record.get("canonical_id")) and not record.get("discovery_platform") == "LinkedIn"
    old_is_aggregator = old_platform in ("LinkedIn", "Indeed", "Glassdoor", "IrishJobs.ie", "Jobs.ie", "Google Jobs")
    aliases = existing.setdefault("aliases", {"titles": [], "urls": [], "sources": []})
    for t in [record.get("title"), existing.get("title")]:
        if t and t != existing.get("title") and t not in aliases["titles"]:
            aliases["titles"].append(t)
    for u in [record.get("original_url"), record.get("discovery_url"), record.get("apply_url")]:
        if u and u != existing.get("original_url") and u not in aliases["urls"]:
            aliases["urls"].append(u)
    for s in [record.get("discovery_platform"), record.get("source_platform")]:
        if s and s not in aliases["sources"]:
            aliases["sources"].append(s)

    if new_is_original and old_is_aggregator:
        # Upgrade canonical record to the employer/ATS original.
        for f in ("company", "title", "location", "location_class", "work_arrangement", "original_url", "apply_url",
                  "ats_url", "source_platform", "canonical_id", "description_excerpt", "posted_at",
                  "posted_approx", "closing_date", "employment_type", "job_type", "salary", "req_ids",
                  "technologies", "skills", "technical_relevance", "experience_requirement", "entry_level",
                  "exact_entry", "is_intern", "is_graduate", "graduate_friendly", "min_years", "max_years",
                  "sponsorship", "sponsorship_evidence", "work_authorisation", "eligibility_notes", "caveats", "arm", "posted_unknown", "posted_date"):
            if record.get(f) not in (None, "", []):
                existing[f] = record[f]
        if record.get("discovery_url"):
            existing["discovery_url"] = record["discovery_url"]
        changes.append("canonical source upgraded to original employer/ATS posting")
    else:
        # Fill missing fields only.
        for f in ("posted_at", "closing_date", "salary", "work_arrangement", "company", "location", "canonical_id", "ats_url"):
            if (not existing.get(f) or existing.get(f) in ("Unknown",)) and record.get(f):
                existing[f] = record[f]
        if existing.get("posted_at") and record.get("posted_approx") is False and existing.get("posted_approx"):
            existing["posted_approx"] = False
            changes.append("posting date confirmed")
    existing["last_seen"] = iso()
    existing["last_verified_at"] = iso()
    existing["verification_timestamp"] = iso()
    existing["verified"] = True
    existing["status"] = "verified"
    existing["_dedupe_keys"] = dedupe_keys(existing)
    existing["dedupe_key"] = next((k for k in existing["_dedupe_keys"] if k.startswith("ctc:")), existing.get("dedupe_key"))
    existing["aliases"] = aliases
    if changes:
        existing.setdefault("change_log", []).append({"at": iso(), "changes": changes})
    return changes


# Field mapping for external seen-job databases such as job-intel db.json.
SEED_FIELD_MAP = {
    "company": ["company", "employer", "company_name"],
    "title": ["title", "job_title", "role", "name"],
    "location": ["location", "job_location"],
    "url": ["url", "apply_url", "original_url", "link", "job_url"],
    "source": ["source", "platform", "ats", "source_platform"],
    "ats": ["ats", "platform", "source"],
    "first_detected": ["first_detected", "first_seen", "discovered_at"],
    "updated": ["updated", "last_checked", "last_seen"],
    "status": ["status", "application_status", "state"],
}


def _seed_pick(item: dict, target: str):
    for field in SEED_FIELD_MAP.get(target, [target]):
        val = item.get(field)
        if val not in (None, ""):
            return val
    return None


def seed_key_for(item: dict) -> dict:
    comp = norm_company(_seed_pick(item, "company"))
    title = norm_title(_seed_pick(item, "title"))
    loc = str(_seed_pick(item, "location") or "")
    city = lower_norm(re.sub(r"\b(?:county|co\.?)\b", "", loc))
    city = re.sub(r"[^a-z0-9 ]+", " ", city).strip()
    city_first = city.split(",")[0].strip() if city else "ireland"
    city_first = re.sub(r"\bcity\b", "", city_first).strip() or "ireland"
    keys = {}
    if comp and title:
        keys[f"ctc:{comp}|{title}|{city_first}"] = True
        keys[f"ct:{comp}|{title}"] = True
    for f in ("url", "apply_url", "original_url", "link", "job_url"):
        u = norm_url(item.get(f))
        if u:
            keys[f"url:{u}"] = True
    return {
        "keys": list(keys),
        "company": _seed_pick(item, "company"), "title": _seed_pick(item, "title"),
        "location": loc, "url": _seed_pick(item, "url"),
        "source": _seed_pick(item, "source"), "ats": _seed_pick(item, "ats"),
        "first_detected": _seed_pick(item, "first_detected"),
        "updated": _seed_pick(item, "updated"), "status": _seed_pick(item, "status"),
        "present_fields": sorted(k for k in item.keys() if not str(k).startswith("_")),
    }


def import_seed(db: dict, seed_path: str) -> dict:
    data = load_json(seed_path)
    if data is None:
        raise FileNotFoundError(seed_path)
    items: list[dict] = []
    container = ""
    if isinstance(data, list):
        items = [x for x in data if isinstance(x, dict)]
        container = "list"
    elif isinstance(data, dict):
        for key in ("vacancies", "jobs"):
            val = data.get(key)
            if isinstance(val, dict):
                items = [v if isinstance(v, dict) else {"title": k} for k, v in val.items()]
                container = key
                break
            if isinstance(val, list):
                items = [x for x in val if isinstance(x, dict)]
                container = key
                break
        if not container:
            if isinstance(data.get("seen"), (list, dict)):
                seen = data["seen"]
                if isinstance(seen, dict):
                    items = [v if isinstance(v, dict) else {"title": k} for k, v in seen.items()]
                else:
                    items = [x for x in seen if isinstance(x, dict)]
                container = "seen"
            elif isinstance(data.get("records"), list):
                items = [x for x in data["records"] if isinstance(x, dict)]
                container = "records"
            else:
                vals = [v for v in data.values() if isinstance(v, dict) and ("title" in v or "job_title" in v)]
                items = vals
                container = "flat-mapping"
    seed = db.setdefault("seed", {"keys": {}, "urls": {}, "count": 0, "imported_at": None, "source_file": None})
    previous_count = int(seed.get("count") or 0)
    added = 0
    skipped_duplicates = 0
    missing_counts: dict[str, int] = {}
    field_presence: dict[str, int] = {}
    source_values: dict[str, int] = {}
    status_values: dict[str, int] = {}
    for item in items:
        info = seed_key_for(item)
        if not info["keys"]:
            continue
        # Skip an entry when all of its keys are already present in the seed.
        if all((k in seed.get("keys", {}) if not k.startswith("url:") else k[4:] in seed.get("urls", {})) for k in info["keys"]):
            skipped_duplicates += 1
            continue
        for k in info["keys"]:
            if k.startswith("url:"):
                seed["urls"][k[4:]] = {"company": info["company"], "title": info["title"], "location": info["location"]}
            else:
                seed["keys"][k] = {"company": info["company"], "title": info["title"], "location": info["location"], "url": info["url"]}
        added += 1
        for target in ("company", "title", "location", "url", "source", "ats", "first_detected", "updated", "status"):
            if info.get(target) in (None, ""):
                missing_counts[target] = missing_counts.get(target, 0) + 1
            else:
                field_presence[target] = field_presence.get(target, 0) + 1
        if info.get("source"):
            source_values[str(info["source"])] = source_values.get(str(info["source"]), 0) + 1
        if info.get("status"):
            status_values[str(info["status"])] = status_values.get(str(info["status"]), 0) + 1
    seed["count"] = previous_count + added
    seed["imported_at"] = iso()
    seed["source_file"] = os.path.basename(seed_path)
    seed["container"] = container
    if isinstance(data, dict) and isinstance(data.get("_meta"), dict):
        seed["meta_note"] = data["_meta"].get("note", "")
        seed["truncated"] = bool(data["_meta"].get("truncated"))
        seed["expected_roles"] = data["_meta"].get("expected_roles")
    seed["schema"] = {
        "container": container,
        "records_seen": len(items),
        "records_imported": added,
        "duplicates_skipped": skipped_duplicates,
        "field_mapping": SEED_FIELD_MAP,
        "field_presence": field_presence,
        "missing_counts": missing_counts,
        "source_values": source_values,
        "status_values": status_values,
        "mapping_note": "Imported by mapping platform to source and ats, last_checked to updated, and application_status to status. Original fields are preserved in data/seed-db.json.",
        "truncated": seed.get("truncated", False),
        "expected_roles": seed.get("expected_roles"),
    }
    return {"imported": added, "duplicates_skipped": skipped_duplicates, "records_seen": len(items), "container": container,
            "missing_counts": missing_counts, "source_values": source_values, "status_values": status_values}


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
STAT_FIELDS = ["attempts", "valid", "duplicates", "false_positives", "new", "verified_now", "entry_yes", "tech_yes", "sponsor_positive"]


def _bucket(db: dict, section: str, key: str) -> dict:
    sec = db.setdefault(section, {})
    b = sec.setdefault(key, {})
    for f in STAT_FIELDS:
        b.setdefault(f, 0)
    b.setdefault("last_run", None)
    return b


def record_stat(db: dict, section: str, key: str, outcome: dict) -> None:
    if not key:
        return
    b = _bucket(db, section, key)
    b["attempts"] += 1
    b["last_run"] = iso()
    status = outcome.get("outcome")
    record = outcome.get("record") or {}
    if status in ("new_verified", "updated", "duplicate", "seed_known"):
        b["valid"] += 1
    if status in ("duplicate", "duplicate_rejected", "seed_known"):
        b["duplicates"] += 1
    elif status in ("rejected", "expired", "fetch_failed", "unverified"):
        b["false_positives"] += 1
    if status == "new_verified":
        b["new"] += 1
        b["verified_now"] += 1
    if record.get("is_tech"):
        b["tech_yes"] += 1
    if record.get("entry_level") is True:
        b["entry_yes"] += 1
    if record.get("sponsorship") in ("Explicitly sponsors", "Sponsorship possible or unclear"):
        b["sponsor_positive"] += 1
