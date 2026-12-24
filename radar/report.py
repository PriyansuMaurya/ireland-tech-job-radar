"""Report generator: new verified jobs, newest first, with every required field."""
from __future__ import annotations

import datetime as dt
import json

from .score import is_strong_alert, sort_newest, sort_ranked
from .util import iso, now_utc, parse_iso


def public_record(r: dict) -> dict:
    out = {}
    for k, v in r.items():
        if k in ("_dedupe_keys", "description"):
            continue
        out[k] = v
    return out


def verified_jobs(db: dict, include_seed: bool = False) -> list[dict]:
    jobs = [j for j in db.get("jobs", {}).values() if j.get("status") == "verified"]
    if not include_seed:
        jobs = [j for j in jobs if not j.get("is_seed")]
    return jobs


def jobs_on_day(db: dict, day: str, include_seed: bool = False) -> list[dict]:
    out = []
    for j in verified_jobs(db, include_seed=include_seed):
        if (j.get("first_seen") or "")[:10] == day:
            out.append(j)
    return out


def select_new(db: dict, since: str | None = None, include_seed: bool = False) -> list[dict]:
    jobs = verified_jobs(db, include_seed=include_seed)
    day = since or now_utc().strftime("%Y-%m-%d")
    out = [j for j in jobs if (j.get("first_seen") or "")[:10] >= day]
    return out


def _fmt_job_text(r: dict, idx: int | None = None) -> str:
    sb = r.get("score_breakdown", {})
    lines = []
    head = f"{r.get('company')} | {r.get('title')}"
    if idx is not None:
        head = f"[{idx}] {head}"
    lines.append(head)
    lines.append(f"  Match score: {r.get('match_score')} | Rank tier: {r.get('rank_tier')} | Status: {r.get('status')}")
    lines.append(f"  Location: {r.get('location')} | Work arrangement: {r.get('work_arrangement')} | City: {r.get('city')}")
    lines.append(f"  Experience requirement: {r.get('experience_requirement')} | Entry level: {r.get('entry_level')} | Job type: {r.get('job_type')}")
    posted_label = "Unknown (posting date not shown)" if r.get("posted_unknown") or not r.get("posted_at") else f"{r.get('posted_at')} ({'approximate' if r.get('posted_approx') else 'exact'})"
    lines.append(f"  Posted: {posted_label} | Closing date: {r.get('closing_date') or 'Not stated'} | Salary: {r.get('salary') or 'Not stated'}")
    lines.append(f"  Arm: {r.get('arm') or 'not assigned'} | Ranked as new: {'no' if r.get('posted_unknown') else 'yes'}")
    lines.append(f"  Technologies and skills: {', '.join(r.get('technologies', [])) or 'Not detected'}")
    lines.append(f"  Sponsorship: {r.get('sponsorship')} | Work authorisation: {r.get('work_authorisation')}")
    lines.append(f"  Source platform: {r.get('source_platform')} | Discovery platform: {r.get('discovery_platform') or 'Direct submit'}")
    lines.append(f"  Original employer/ATS URL: {r.get('original_url')}")
    lines.append(f"  Apply URL: {r.get('apply_url')}")
    if r.get("discovery_url") and r.get("discovery_url") != r.get("original_url"):
        lines.append(f"  Discovery URL: {r.get('discovery_url')}")
    lines.append(f"  Verification timestamp: {r.get('verification_timestamp')} | Verified: {r.get('verified')}")
    lines.append(f"  Score breakdown: " + ", ".join(f"{k}={v}" for k, v in sb.items()))
    if r.get("eligibility_notes"):
        lines.append("  Eligibility notes: " + "; ".join(r["eligibility_notes"]))
    if r.get("caveats"):
        lines.append("  Caveats: " + "; ".join(r["caveats"]))
    if r.get("experience_reasons"):
        lines.append("  Experience evidence: " + "; ".join(r["experience_reasons"][:2]))
    lines.append(f"  Description excerpt: {r.get('description_excerpt', '')[:400]}")
    return "\n".join(lines)


def print_report(db: dict, since: str | None = None, sort: str = "newest", include_seed: bool = False,
                 limit: int | None = None, json_out: bool = False, min_score: float | None = None,
                 strong_only: bool = False) -> str:
    jobs = select_new(db, since, include_seed)
    if min_score is not None:
        jobs = [j for j in jobs if float(j.get("match_score", 0)) >= min_score]
    if strong_only:
        jobs = [j for j in jobs if is_strong_alert(j)]
    jobs = sort_ranked(jobs) if sort == "rank" else sort_newest(jobs)
    total = len(jobs)
    if limit:
        jobs = jobs[:limit]
    if json_out:
        out = json.dumps([public_record(j) for j in jobs], indent=2, ensure_ascii=False)
        print(out)
        return out
    day = since or now_utc().strftime("%Y-%m-%d")
    if not jobs:
        print(f"No new verified jobs since {day}.")
        return ""
    shown = f"{total}" if not limit or limit >= total else f"{len(jobs)} of {total}"
    lines = [f"New verified jobs since {day} ({shown}), sorted by {'rank' if sort == 'rank' else 'newest first'}:", ""]
    for i, j in enumerate(jobs, 1):
        lines.append(_fmt_job_text(j, i))
        lines.append("")
    out = "\n".join(lines)
    print(out)
    return out
