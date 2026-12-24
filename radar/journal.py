"""Journal generation: README, daily, jobs, sources, queries, companies, metrics, experiments, knowledge."""
from __future__ import annotations

import datetime as dt
import os
import subprocess
from collections import Counter, defaultdict

from .daily_report import render_daily_report
from .report import public_record, select_new, verified_jobs
from .score import is_strong_alert, sort_newest, sort_ranked
from .util import iso, load_json, md_escape, now_utc, parse_iso, save_json, truncate

REPO_NAME = "ireland-tech-job-radar"

KNOWLEDGE_BASE = """# Job search knowledge base

This file holds the durable rules and learnings for Pre's Ireland technology job search. The pipeline appends measured insights below the rules on every journal run.

## Candidate profile

| Field | Detail |
| --- | --- |
| Name | Priyanshu (Pre) Maurya |
| Degree | MSc Financial Technology, University of Galway, graduated December 2026 |
| Prior degree | BEng Computer Engineering, Mumbai |
| Work experience | None (0 years) |
| Target | Graduate, intern and entry-level technology roles in the Republic of Ireland, including Ireland-based remote and hybrid roles |
| Eligibility note | A Dec 2026 graduate can be inside "graduating by summer 2027" windows, but rules that say "graduating by summer 2026" or "class of 2027 only" need a check |

## Location rules

- Accept every part of the Republic of Ireland, not just Dublin: Dublin, Cork, Galway, Limerick, Waterford, Kilkenny, Athlone, Sligo, Mayo, Kildare, Meath, Wicklow, Clare, Kerry, Donegal, Tipperary, Laois, Westmeath, Offaly, Longford, Roscommon, Leitrim, Cavan, Monaghan, Carlow, Wexford, Louth and every other Irish town or county.
- Accept Ireland-wide remote, Ireland-based remote, and hybrid roles that require living in Ireland.
- Reject Northern Ireland (Belfast, Derry, Newry and similar) and foreign locations. Reject "Dublin, Ohio" and other US Dublin traps.
- A bare "Remote" with no Ireland evidence is rejected unless the description says the role is based in Ireland.

## Experience rules

- Keep: 0 years, 0 to 1 years, 0 to 12 months, recent or new graduates, final-year students where eligible, interns, graduate trainees, juniors, entry level, associate, Engineer I, early career, emerging talent, university graduate.
- Keep 1 to 2 years only when the description clearly targets graduates or early-career people.
- Reject roles that genuinely need 2 or more years of professional experience, and mid, senior, lead, principal, staff, manager, architect or director titles.
- Never trust an "entry level" board label. Read the description. The pipeline does not use board labels as evidence.
- If no experience is stated, a strong technical role stays as "unclear experience" in rank tier 4, not as an exact entry-level match.

## Technology rules

- Keep software engineering, backend, frontend, full stack, web, mobile, languages, frameworks, APIs, cloud, DevOps, platform, SRE, infrastructure, systems, Linux, Kubernetes, Docker, Terraform, CI/CD, automation, cloud/technical/application/production support, technically relevant IT support, network engineering, sysadmin, cybersecurity, SOC, security engineering, QA, software testing, automation testing, test engineering, data engineering, data analytics, BI, SQL, database engineering, AI, ML, generative AI, LLMs, MLOps, computer vision, NLP, data science, robotics, embedded, firmware, IoT, hardware software engineering, solutions engineering, forward deployed engineering, technical consulting, technical implementation, technical operations, developer tools, developer experience, observability, reliability engineering, technically oriented technical product roles and legitimate blockchain or Web3 technical roles.
- Reject retail, hospitality, restaurants, hotels, warehousing, general admin, customer service, sales, marketing, HR, finance, accounting, healthcare, construction, legal and teaching roles unless the role is fundamentally technical.
- A tech company does not make every job there a tech job. Account Executive at Stripe is rejected.

## Sponsorship rules

- Categories: Explicitly sponsors, Sponsorship possible or unclear, No sponsorship, Requires existing work authorisation.
- Never claim sponsorship without a phrase in the posting. Default is "Sponsorship possible or unclear".
- Do not drop a strong job just because sponsorship is not mentioned.
- Ireland's Critical Skills Employment Permit list covers many software, cloud, data, AI, cybersecurity and engineering roles. This is context for Pre, not proof that an employer sponsors.

## Source and verification rules

- Prefer the original employer or ATS posting. Aggregators are discovery tools only.
- If a job is only on an aggregator, try to find the original through the employer board registry, requisition IDs, or an external apply link.
- One job across LinkedIn, Indeed, Google, Greenhouse, the company site, Glassdoor and Reddit is one job. Dedupe by ATS canonical ID, requisition ID, URL, employer plus title plus city, then fuzzy title for the same employer and city.
- Reject dead, expired, closed, duplicate and obviously scraped jobs. Never report them as new.
- If the posting date is missing, keep it unknown and never rank the role as new or fresh. If only a date is shown, mark it approximate.
- Do not re-report a job unless something meaningful changed, such as salary appearing, a closing date appearing, reopening, or a confirmed posting date.

## Query rules

- Use many small targeted queries, not one giant Boolean.
- The default cycle runs every 2 hours. Search the last 2 hours first, expand to 12 hours, then 24 hours.
- Each query and source is scored on found, valid, duplicates, false positives, new jobs, entry-level accuracy, technical relevance and sponsorship relevance.
- Weak queries are marked low_priority and checked every 24 hours instead of every cycle. Strong queries become priority. No source is deleted; noisy sources are still checked periodically.

## Pilot notes

- LinkedIn guest search works from a server with a normal browser User-Agent and returns structured job cards. Use low volume and short pauses.
- Greenhouse, Lever, Ashby and SmartRecruiters public JSON endpoints work without credentials and give exact titles, locations, posting dates and full descriptions. Prefer them for verification.
- Workday tenant endpoints can rate limit (HTTP 429). Treat 429 as retry later, not a dead job.
- IrishJobs.ie returns HTTP 403 to automated requests and Jobs.ie returned a JavaScript shell in the pilot. Use them through manual sweeps and submit the original employer or ATS URL.
"""


def _table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        out.append("| " + " | ".join(md_escape(str(c)) for c in row) + " |")
    return "\n".join(out)


def _job_row(r: dict) -> list:
    return [
        r.get("match_score"), r.get("rank_tier"), r.get("company"), r.get("title"),
        r.get("location"), r.get("work_arrangement"), r.get("experience_requirement"),
        r.get("job_type"), "Unknown" if r.get("posted_unknown") or not r.get("posted_at") else (r.get("posted_date") or str(r.get("posted_at"))[:10]), r.get("sponsorship"),
        r.get("source_platform"), r.get("original_url"), r.get("apply_url"),
    ]


JOB_TABLE_HEADERS = ["Score", "Tier", "Company", "Title", "Location", "Arrangement", "Experience", "Job type", "Posted", "Sponsorship", "Source", "Original URL", "Apply URL"]


def _job_details(r: dict, heading_level: str = "###") -> str:
    lines = [f"{heading_level} {r.get('company')} - {r.get('title')}"]
    lines.append("")
    rows = [
        ["Match score", f"{r.get('match_score')} (tier {r.get('rank_tier')})"],
        ["Company", r.get("company")],
        ["Job title", r.get("title")],
        ["Location", r.get("location")],
        ["Remote, hybrid or onsite", r.get("work_arrangement")],
        ["Experience requirement", r.get("experience_requirement")],
        ["Job type", r.get("job_type")],
        ["Posting date and time", "Unknown (posting date not shown; never ranked as new)" if r.get('posted_unknown') or not r.get('posted_at') else f"{r.get('posted_at')} ({'approximate' if r.get('posted_approx') else 'exact'})"],
        ["Closing date", r.get("closing_date") or "Not stated"],
        ["Salary", r.get("salary") or "Not stated"],
        ["Technologies and skills", ", ".join(r.get("technologies", [])) or "Not detected"],
        ["Sponsorship", r.get("sponsorship")],
        ["Work authorisation", r.get("work_authorisation")],
        ["Source platform", r.get("source_platform")],
        ["Discovery platform", r.get("discovery_platform") or "Direct submit"],
        ["Original employer or ATS URL", r.get("original_url")],
        ["Apply URL", r.get("apply_url")],
        ["Discovery URL", r.get("discovery_url") or "Same as original"],
        ["Verification timestamp", r.get("verification_timestamp")],
        ["Query arm (exp-004)", r.get("arm") or "not assigned"],
        ["Match score breakdown", ", ".join(f"{k} {v}" for k, v in (r.get("score_breakdown") or {}).items())],
    ]
    lines.append(_table(["Field", "Value"], rows))
    if r.get("caveats"):
        lines.append("")
        lines.append("**Caveats:** " + "; ".join(r["caveats"]))
    if r.get("eligibility_notes"):
        lines.append("")
        lines.append("**Eligibility check:** " + "; ".join(r["eligibility_notes"]))
    if r.get("experience_reasons"):
        lines.append("")
        lines.append("**Experience evidence:** " + "; ".join(r["experience_reasons"][:2]))
    if r.get("sponsorship_evidence"):
        lines.append("")
        lines.append("**Sponsorship evidence:** " + "; ".join(r["sponsorship_evidence"]))
    lines.append("")
    lines.append("**Description excerpt:** " + truncate(r.get("description_excerpt", "").replace("\n", " "), 420))
    return "\n".join(lines)


def _pct(a: int, b: int) -> str:
    return f"{(100.0 * a / b):.0f}%" if b else "n/a"


def _rate(stats: dict, num: str) -> str:
    return _pct(stats.get(num, 0), stats.get("attempts", 0))


def _source_stats(db: dict, sid: str) -> dict:
    return db.get("source_stats", {}).get(sid, {})


def _overall(db: dict) -> dict:
    jobs = verified_jobs(db, include_seed=False)
    rejected = db.get("rejected", {})
    attempts = sum(s.get("attempts", 0) for s in db.get("source_stats", {}).values())
    new = sum(s.get("new", 0) for s in db.get("source_stats", {}).values())
    return {
        "verified_unique": len(jobs),
        "new_verified": new,
        "rejected_false_positives": len(rejected),
        "candidate_attempts": attempts,
        "strong_open_jobs": sum(1 for j in jobs if is_strong_alert(j)),
        "seed_count": db.get("seed", {}).get("count", 0),
        "runs": len(db.get("runs", [])),
        "submissions": len(db.get("submissions", [])),
        "alerts": len(db.get("alerts", [])),
    }


# ---------------------------------------------------------------------------
# README
# ---------------------------------------------------------------------------
def render_readme(db: dict, companies_reg, sources_reg, queries_reg, profile: dict, settings: dict) -> str:
    ov = _overall(db)
    today = now_utc().strftime("%Y-%m-%d")
    last_run = db.get("meta", {}).get("last_cycle_at") or "No run yet"
    jobs = sort_ranked([j for j in verified_jobs(db) if not j.get("is_seed")])
    top = jobs[:8]
    lines = [
        f"# {REPO_NAME}",
        "",
        "Job search intelligence log for **Priyanshu (Pre) Maurya**.",
        "",
        "Pre is an Irish MSc Financial Technology graduate (University of Galway, December 2026) with a BEng in Computer Engineering from Mumbai and no work experience. This repo finds graduate and entry-level technology work across the Republic of Ireland, verifies each job, filters out noise, scores the fit, removes duplicates and keeps a permanent daily journal.",
        "",
        "## Mission",
        "",
        "- Find every relevant technology job discoverable in Ireland, with maximum coverage and minimum false positives.",
        "- Cover the whole Republic of Ireland, plus Ireland-wide remote and Ireland-based hybrid roles.",
        "- Keep only roles suited to a 0 to 1 year graduate: graduate, intern, junior, entry level, associate, Engineer I, early career.",
        "- Verify every job on the employer or ATS page before reporting it.",
        "- Never apply for Pre. The repo only discovers, verifies, scores and reports.",
        "",
        "## Current snapshot",
        "",
        _table(["Metric", "Value"], [
            ["Last cycle", last_run],
            ["Journal date", today],
            ["Verified unique jobs (new to this repo)", ov["verified_unique"]],
            ["Strong open jobs", ov["strong_open_jobs"]],
            ["Rejected false positives", ov["rejected_false_positives"]],
            ["Candidate attempts", ov["candidate_attempts"]],
            ["Seed roles loaded", ov["seed_count"]],
            ["Runs logged", ov["runs"]],
        ]),
        "",
        "## Commands",
        "",
        "All commands use Python 3.10+ and the standard library only. Run them from the repo root.",
        "",
        "```bash",
        "# Submit one candidate (fetches page, verifies, scores, dedupes, updates the journal)",
        "python3 radar.py submit --company \"Stripe\" --title \"Software Engineer, New Grad\" --location \"Dublin, Ireland\" --url \"https://job-boards.greenhouse.io/stripe/jobs/8130881\" --source linkedin-guest",
        "",
        "# Submit a JSON file with one job or a list of jobs",
        "python3 radar.py submit --file candidates/example.json",
        "",
        "# Sweep LinkedIn guest search with the registered queries (default windows 2h, 12h, 24h)",
        "python3 radar.py sweep --source linkedin --window-hours 24 --max-results 5",
        "",
        "# Sweep one query or one query group",
        "python3 radar.py sweep --source linkedin --query linkedin-graduate-software --window-hours 72",
        "",
        "# Recheck known employers with verified ATS boards",
        "python3 radar.py watch --company stripe --company dnb --company pinterest",
        "python3 radar.py watch --all",
        "",
        "# Report new verified jobs since today (newest first), or by rank",
        "python3 radar.py report",
        "python3 radar.py report --since 2026-12-24 --sort rank",
        "python3 radar.py report --json --limit 20",
        "",
        "# Query and source scoreboard, plus learning-loop tuning",
        "python3 radar.py scoreboard",
        "python3 radar.py tune",
        "",
        "# Activate the exp-004 query arm for the current UTC hour (odd = arm A, even = arm B)",
        "python3 radar.py arm",
        "python3 radar.py arm --hour 1 --no-journal",
        "",
        "# Import the seed database (maps platform to source and ats, last_checked to updated, application_status to status)",
        "python3 radar.py import-seed data/seed-db.json",
        "python3 radar.py import-seed /mnt/archil/buffy/work/job-intel/db.json",
        "",
        "# Rebuild all journal files, or verify one stored job again",
        "python3 radar.py journal",
        "python3 radar.py verify <job-id>",
        "```",
        "",
        "## How to submit candidates",
        "",
        "Send any of these to the pipeline. The URL is the only required field.",
        "",
        "1. One-line CLI call:",
        "",
        "```bash",
        "python3 radar.py submit --company \"Dun & Bradstreet\" --title \"Graduate Software Engineer\" --location \"Dublin, Ireland\" --url \"https://ie.linkedin.com/jobs/view/graduate-software-engineer-at-dun-bradstreet-4502892147\" --source linkedin-guest --query-id exp-004-arm-a --arm A",
        "```",
        "",
        "2. JSON file (`candidates/example.json`), one object or a list:",
        "",
        "```json",
        "{",
        "  \"company\": \"Dun & Bradstreet\",",
        "  \"title\": \"Graduate Software Engineer\",",
        "  \"location\": \"Dublin, Ireland\",",
        "  \"url\": \"https://ie.linkedin.com/jobs/view/graduate-software-engineer-at-dun-bradstreet-4502892147\",",
        "  \"source\": \"linkedin-guest\",",
        "  \"source_platform\": \"LinkedIn\",",
        "  \"query_id\": \"linkedin-graduate-software\"",
        "}",
        "```",
        "",
        "Accepted fields: `company`, `title`, `location`, `url` (required), `source`, `source_platform`, `query_id`, `arm`, `caveats`, `posted_hint`. Use `query_id` from `data/queries.json` or pass `--query-id` and `--arm A` or `--arm B` on the CLI, or `query_id` and `arm` in JSON, so the scoreboard and daily report compare exp-004 arms and show the query id. The pipeline then:",
        "",
        "1. Fetches the page. For aggregator links it tries to resolve the original employer or ATS posting through the company registry, requisition IDs or external apply links.",
        "2. Verifies the job is live, in the Republic of Ireland, a technology role, and entry-level suitable. It reads the description, not the board label.",
        "3. Extracts experience, job type, dates, salary, technologies and sponsorship evidence.",
        "4. Scores the match from 0 to 1 and assigns a rank tier from 1 to 5.",
        "5. Dedupes by ATS ID, requisition ID, URL, employer plus title plus city and fuzzy title. The original employer or ATS page is canonical.",
        "6. Updates `data/db.json`, writes the journal files and the daily report, and commits if the repo is a git clone. It prints an alert at once for a strong new job.",
        "",
        "Hard rules: a missing posting date stays unknown and is never ranked as a new or fresh role; a role must be in the Republic of Ireland or Ireland-based remote; genuine 2+ years experience is rejected even if the label says junior; agency ads that hide the employer are rejected; never apply to anything and never contact an employer. Only new or materially changed roles are reported.",
        "",
        "## Query arms (exp-004)",
        "",
        "The 2-hourly workflow alternates arms by UTC hour. Odd UTC hours activate arm A, the top ATS bundle query for Greenhouse, Lever, Ashby, SmartRecruiters and Workable with Ireland graduate or junior terms. Even UTC hours activate arm B, one broad Dublin query and one broad Galway, Cork, Limerick or Waterford query. The scheduled workflow runs hourly so each arm gets one run every two hours. `python3 radar.py arm` writes `data/active-arm.json` and logs the active arm. Every verified job records the arm from its query id or candidate file, and `scoreboard` compares arms.",
        "",
        "Set `RADAR_ALERT_WEBHOOK` to a Slack, Discord or ntfy webhook URL to push strong alerts out of the terminal. The value stays in the environment, never in the repo.",
        "",
        "## Journal files",
        "",
        "- [daily/](daily/): one file per day with sources, searches, discovered jobs, unique jobs, verified jobs, false positives, best sources, best queries, companies discovered, jobs worth applying to, what worked, what failed, what changed and what to test next.",
        "- [jobs/](jobs/): verified jobs discovered that day, newest first, with every required field.",
        "- [sources.md](sources.md): living source registry with measured performance.",
        "- [queries.md](queries.md): query registry, grouped, with performance and tuning status.",
        "- [companies.md](companies.md): employer registry, ATS, tier and Irish locations.",
        "- [metrics.md](metrics.md): overall metrics, source and query scoreboard, ranking tiers and daily trend.",
        "- [experiments.md](experiments.md): tests run and results.",
        "- [knowledge/job-search.md](knowledge/job-search.md): durable rules and learnings.",
        "- [reports/daily/](reports/daily/): one progress report per day with the 11 fixed sections, badges, emoji and tables. Green marks new or success, blue marks open, amber marks a warning and red marks a failure.",
        "",
        "## Data model",
        "",
        "`data/db.json` stores verified jobs, rejected candidates, submissions, runs, query stats, source stats, alerts, tuning log and experiments. Each job record has:",
        "",
        "`id`, `company`, `title`, `location`, `city`, `work_arrangement`, `experience_requirement`, `min_years`, `max_years`, `entry_level`, `exact_entry`, `job_type`, `posted_at`, `posted_date`, `posted_approx`, `closing_date`, `salary`, `technologies`, `skills`, `technical_relevance`, `sponsorship`, `sponsorship_evidence`, `work_authorisation`, `source_platform`, `discovery_platform`, `original_url`, `apply_url`, `discovery_url`, `canonical_id`, `req_ids`, `verification_timestamp`, `verified`, `match_score`, `score_breakdown`, `rank_tier`, `status`, `eligibility_notes`, `caveats`, `arm`, `posted_unknown`, `aliases`, `change_log`, `first_seen`, `last_seen`.",
        "",
        "`data/queries.json`, `data/sources.json` and `data/companies.json` are the living registries. `data/db.json` is the operational database.",
        "",
        "## Ranking",
        "",
        "Match score weights: experience fit 0.22, graduate status 0.13, technical relevance 0.18, skills match 0.12, Ireland location 0.10, freshness 0.10, employer quality 0.05, sponsorship potential 0.05, progression 0.05.",
        "",
        "Rank tiers:",
        "",
        "1. Fresh exact entry-level technology match.",
        "2. Fresh graduate or intern technology role.",
        "3. Fresh 0 to 1 year technical role.",
        "4. Strong technical role with unclear experience.",
        "5. Older or still-open role with unknown posting date. Missing dates are never ranked as new or fresh.",
        "",
        "`report` defaults to newest first, then entry-level fit, technical match, sponsorship potential and employer quality. `report --sort rank` uses the tier order above. Daily journals use the tier order.",
        "",
        "## Latest verified jobs",
        "",
    ]
    if top:
        lines.append(_table(JOB_TABLE_HEADERS, [_job_row(r) for r in top]))
    else:
        lines.append("No verified jobs yet.")
    lines += [
        "",
        "## Repo layout",
        "",
        "```",
        "radar.py                  CLI entry point",
        "radar/                    pipeline modules (stdlib only)",
        "config/                   profile and settings",
        "data/                     db.json and living registries",
        "reports/                  alerts and generated reports",
        "candidates/               candidate submission examples",
        "daily/ jobs/              daily journal and job lists",
        "sources.md queries.md companies.md metrics.md experiments.md",
        "knowledge/job-search.md  playbook and learnings",
        "tests/                    unit tests for the filter rules",
        ".github/workflows/        optional scheduled cycle",
        "```",
        "",
        "## Notes",
        "",
        "- No credentials or secrets belong in this repo.",
        "- The repo never submits an application.",
        "- Numbers in the journal come from `data/db.json` and are regenerated; do not hand-edit generated files.",
        "- The repo was seeded and run from the terminal with live Irish postings. See the first daily entry for the pilot record.",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Daily and jobs files
# ---------------------------------------------------------------------------
def render_daily(db: dict, day: str, companies_reg, sources_reg, queries_reg) -> str:
    jobs = sort_newest([j for j in verified_jobs(db) if (j.get("first_seen") or "")[:10] == day])
    runs = [r for r in db.get("runs", []) if (r.get("started_at") or "")[:10] == day]
    subs = [s for s in db.get("submissions", []) if (s.get("at") or "")[:10] == day]
    rej_ids = set()
    for s in subs:
        if s.get("outcome") == "rejected" and s.get("job_id"):
            rej_ids.add(s["job_id"])
    rejected = [db["rejected"][i] for i in rej_ids if i in db.get("rejected", {})]
    dup_events = [s for s in subs if s.get("outcome") == "duplicate"]
    search_count = sum(len(r.get("queries", [])) for r in runs)
    watch_count = sum(len(r.get("companies", [])) for r in runs)
    sources_today = sorted(set(sum([r.get("source_ids", []) for r in runs], [])))
    new_companies = [c for c in db.get("discovered_companies", []) if (c.get("at") or "")[:10] == day]
    strong = [j for j in jobs if is_strong_alert(j)]
    best_q = []
    for r in runs:
        for o in r.get("outcomes", []):
            pass
    # Per-query performance for today
    q_today = []
    for q in queries_reg.get("queries", []):
        st = db.get("query_stats", {}).get(q["id"], {})
        if st.get("attempts", 0):
            q_today.append((q["id"], q.get("query", ""), st))
    q_today.sort(key=lambda x: (x[2].get("new", 0), x[2].get("valid", 0)), reverse=True)
    s_today = []
    for sid, st in db.get("source_stats", {}).items():
        if st.get("attempts", 0):
            s_today.append((sid, st))
    s_today.sort(key=lambda x: (x[1].get("new", 0), x[1].get("valid", 0)), reverse=True)
    tuning_today = [t for t in db.get("tuning_log", []) if (t.get("at") or "")[:10] == day]
    exps_today = [e for e in db.get("experiments", []) if (e.get("at") or "")[:10] == day]

    lines = [
        f"# Daily journal - {day}",
        "",
        "> Read time: 5 to 10 minutes. Generated from `data/db.json`.",
        "",
        "## Snapshot",
        "",
        _table(["Metric", "Today"], [
            ["Sources searched", ", ".join(sources_today) or "none"],
            ["Searches run (queries / companies)", f"{search_count} / {watch_count}"],
            ["Candidates submitted or discovered", len(subs) if subs else sum(r.get("found", 0) for r in runs)],
            ["Unique jobs verified today", len(jobs)],
            ["Strong open jobs today", len(strong)],
            ["False positives rejected", len(rejected)],
            ["Duplicate submissions removed", len(dup_events)],
            ["Companies newly discovered", len(new_companies)],
            ["Runs logged", len(runs)],
        ]),
        "",
        "## Jobs worth applying to",
        "",
    ]
    if jobs:
        lines.append(_table(JOB_TABLE_HEADERS, [_job_row(r) for r in sort_ranked(jobs)]))
        lines.append("")
        lines.append("Full fields for each job are in [jobs/" + day + ".md](../jobs/" + day + ".md).")
    else:
        lines.append("No new verified jobs today.")
    lines += ["", "## Sources and searches", ""]
    if runs:
        rows = []
        for r in runs:
            rows.append([
                (r.get("started_at") or "")[11:19], r.get("type"), len(r.get("queries", [])),
                ", ".join(r.get("queries", [])[:4]) or len(r.get("companies", [])),
                r.get("found", 0), r.get("valid", 0), r.get("new", 0), r.get("duplicates", 0),
                r.get("rejected", 0) + r.get("unverified", 0), len(r.get("errors", [])),
            ])
        lines.append(_table(["Time UTC", "Run type", "Queries", "Companies searched" if watch_count else "Queries searched", "Found", "Valid", "New", "Duplicates", "Rejected", "Errors"], rows))
        lines.append("")
        lines.append("Window(s): " + ", ".join(f"{w}h" for w in sorted(set(sum([r.get('windows', []) for r in runs], []))))) 
    else:
        lines.append("No sweep runs logged today. Direct candidate submissions are listed below.")
    if subs:
        lines += ["", "### Candidate outcomes", ""]
        rows = []
        for s in subs:
            inp = s.get("input", {})
            rows.append([
                (s.get("at") or "")[11:19], s.get("outcome"), inp.get("source") or inp.get("source_id") or "",
                inp.get("company") or s.get("company") or "", inp.get("title") or s.get("title") or "",
                s.get("url") or inp.get("url") or "", "; ".join(s.get("reasons", [])[:2]),
            ])
        lines.append(_table(["Time UTC", "Outcome", "Source", "Company", "Title", "URL", "Reason"], rows))
    lines += ["", "## False positives and duplicates", ""]
    if rejected:
        rows = []
        for r in sort_newest(rejected):
            rows.append([r.get("company"), r.get("title"), r.get("location"), r.get("original_url"), "; ".join(r.get("rejection_codes", [])[:3])])
        lines.append(_table(["Company", "Title", "Location", "URL", "Rejection reason"], rows))
    else:
        lines.append("No rejected candidates today.")
    if dup_events:
        lines += ["", "Duplicates removed today:", ""]
        rows = []
        for d in dup_events:
            rows.append([(d.get("at") or "")[11:19], d.get("company") or d.get("input", {}).get("company"), d.get("title") or d.get("input", {}).get("title"), d.get("job_id"), "; ".join(d.get("reasons", []))])
        lines.append(_table(["Time UTC", "Company", "Title", "Kept job", "Match reason"], rows))
    lines += ["", "## Best sources and queries", ""]
    if s_today:
        lines.append(_table(["Source", "Candidates", "Valid", "New", "Duplicates", "False positives", "Precision"],
                            [[sid, st.get("attempts", 0), st.get("valid", 0), st.get("new", 0), st.get("duplicates", 0), st.get("false_positives", 0), _rate(st, "valid")] for sid, st in s_today[:8]]))
    else:
        lines.append("No source statistics yet.")
    if q_today:
        lines += ["", _table(["Query", "Text", "Candidates", "Valid", "New", "Precision", "Status"],
                             [[qid, truncate(text, 70), st.get("attempts", 0), st.get("valid", 0), st.get("new", 0), _rate(st, "valid"), next((q.get("status", "active") for q in queries_reg.get("queries", []) if q["id"] == qid), "")] for qid, text, st in q_today[:8]])]
    lines += ["", "## Companies discovered today", ""]
    if new_companies:
        lines.append(_table(["Company", "Via", "Domain"], [[c.get("name"), c.get("via"), c.get("domain") or "unknown"] for c in new_companies]))
    else:
        lines.append("No new companies today.")
    lines += ["", "## What worked, what failed, what changed", ""]
    worked = []
    failed = []
    for r in runs:
        if r.get("new", 0) > 0:
            worked.append(f"{r.get('type')} run produced {r.get('new')} new verified jobs from {len(r.get('queries', []))} queries and {len(r.get('companies', []))} companies.")
        if r.get("rejected", 0) > 0:
            failed.append(f"{r.get('type')} run rejected {r.get('rejected')} candidates as false positives (experience, location or non-tech filters).")
        for e in r.get("errors", []):
            failed.append(f"{e.get('query') or e.get('company')}: {e.get('error')}")
    for sid, st in s_today[:3]:
        if st.get("new", 0):
            worked.append(f"Source {sid}: {st.get('new')} new jobs from {st.get('attempts', 0)} candidates ({_rate(st, 'valid')} valid).")
    for j in jobs[:3]:
        worked.append(f"Verified live posting for {j.get('company')} - {j.get('title')} on {j.get('source_platform')}.")
    if not worked:
        worked.append("Nothing qualified yet today.")
    lines.append("- **Worked:** " + " ".join(worked))
    lines.append("- **Failed:** " + (" ".join(failed) if failed else "No blocking failures today."))
    changed = [f"{t.get('target')} moved from {t.get('from')} to {t.get('to')} ({t.get('reason')})." for t in tuning_today]
    if changed:
        lines.append("- **Changed in strategy:** " + " ".join(changed))
    else:
        lines.append("- **Changed in strategy:** No automatic query or source tuning triggered today; sample sizes are still below the tuning threshold.")
    lines += ["", "## What to test next", ""]
    next_items = []
    if any("irishjobs" in str(e).lower() or "403" in str(e.get("error", "")) for r in runs for e in r.get("errors", [])):
        next_items.append("Try IrishJobs.ie through a manual sweep and submit the original employer URL. Automated requests returned a block.")
    if any("jobs.ie" in str(e).lower() or "JavaScript" in str(e.get("error", "")) for r in runs for e in r.get("errors", [])):
        next_items.append("Check Jobs.ie manually in a browser and submit one original ATS URL to test the parser.")
    if not next_items:
        next_items.append("Expand the LinkedIn guest sweep to the next query group with a 2 hour window, then 12 and 24 hour windows.")
        next_items.append("Run `python3 radar.py watch --all` to recheck every verified ATS employer for new graduate roles.")
        next_items.append("Test one Workday employer with a junior software role to confirm the Workday detail parser.")
    if exps_today:
        lines += [f"- Experiment: {e.get('name')} -> {e.get('result')}" for e in exps_today]
    else:
        lines += [f"- {x}" for x in next_items]
    lines.append("")
    return "\n".join(lines)


def render_jobs_day(db: dict, day: str) -> str:
    jobs = sort_newest([j for j in verified_jobs(db, include_seed=True) if (j.get("first_seen") or "")[:10] == day])
    lines = [f"# Verified jobs - {day}", "", f"{len(jobs)} jobs verified on {day}, newest first, then entry-level fit, technical match, sponsorship potential and employer quality.", ""]
    if not jobs:
        lines.append("No verified jobs on this date.")
        return "\n".join(lines)
    lines.append(_table(JOB_TABLE_HEADERS, [_job_row(r) for r in jobs]))
    lines += ["", "## Full records", ""]
    ranked = sort_ranked(jobs)
    for i, r in enumerate(ranked, 1):
        lines.append(f"Rank {i} of {len(ranked)} by entry-level fit.")
        lines.append("")
        lines.append(_job_details(r, "###"))
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Registries and metrics
# ---------------------------------------------------------------------------
def render_sources(db: dict, sources_reg: dict) -> str:
    sources = sources_reg.get("sources", [])
    lines = [
        "# Sources",
        "",
        "Living registry of job platforms, ATS platforms, search engines, communities and employer career pages. Performance comes from `data/db.json`.",
        "",
        "Access legend: `api` = public JSON endpoint used by the pipeline; `html` = public HTML page; `submit` = discovery happens in a manual sweep and candidates are submitted to the pipeline; `blocked` = automated access blocked during the pilot; `manual` = human review only.",
        "",
    ]
    groups = defaultdict(list)
    for s in sources:
        groups[s.get("category", "Other")].append(s)
    for cat in sorted(groups):
        lines += [f"## {cat}", ""]
        rows = []
        for s in groups[cat]:
            st = _source_stats(db, s["id"])
            rows.append([
                s.get("name"), s.get("access"), s.get("adapter") or "-", s.get("priority", "normal"),
                "yes" if s.get("enabled", True) else "no", s.get("url", ""),
                st.get("attempts", 0), st.get("new", 0), _rate(st, "valid"), s.get("notes", ""),
            ])
        lines.append(_table(["Source", "Access", "Adapter", "Priority", "Enabled", "URL", "Candidates", "New", "Valid rate", "Notes"], rows))
        lines.append("")
    return "\n".join(lines)


def render_queries(db: dict, queries_reg: dict) -> str:
    queries = queries_reg.get("queries", [])
    lines = [
        "# Queries",
        "",
        "Query registry for recurring sweeps. Search engine queries are small and targeted: one site, one location or level, and at most a small OR group. The default cycle searches 2 hours first, then 12, then 24.",
        "",
        "Status: `active` = every cycle; `priority` = every cycle, high value; `low_priority` = every 24 hours; `retired` = kept for history only.",
        "",
    ]
    groups = defaultdict(list)
    for q in queries:
        groups[q.get("group", "Other")].append(q)
    for g in sorted(groups):
        lines += [f"## {g}", ""]
        rows = []
        for q in groups[g]:
            st = db.get("query_stats", {}).get(q["id"], {})
            rows.append([
                q["id"], q.get("adapter"), q.get("query"), q.get("status", "active"),
                st.get("runs", 0), st.get("attempts", 0), st.get("valid", 0), st.get("duplicates", 0),
                st.get("false_positives", 0), st.get("new", 0),
                _pct(st.get("entry_yes", 0), st.get("attempts", 0)),
                _pct(st.get("tech_yes", 0), st.get("attempts", 0)),
                _rate(st, "valid"),
            ])
        lines.append(_table(["ID", "Adapter or engine", "Query", "Status", "Runs", "Found", "Valid", "Duplicates", "False positives", "New", "Entry accuracy", "Tech relevance", "Precision"], rows))
        lines.append("")
    return "\n".join(lines)


def render_companies(db: dict, companies_reg: dict) -> str:
    comps = companies_reg.get("companies", [])
    lines = [
        "# Companies",
        "",
        "Living employer registry. Tier 1 is a large global technology, fintech or cloud employer with a strong graduate market; tier 2 is a strong technology employer or scaleup; tier 3 is an unranked or smaller employer. `ATS verified` means the pipeline fetched the public board successfully. Employers with `needs_discovery` still need an ATS or careers URL check.",
        "",
        _table(["Company", "Category", "Tier", "ATS", "ATS verified", "Careers URL", "Irish locations", "Discovered via", "Discovered at"],
               [[c.get("name"), c.get("category"), c.get("tier"), (c.get("ats") or {}).get("type", "-") if c.get("ats") else "-",
                 "yes" if c.get("ats_verified") else "no", c.get("careers_url", ""), ", ".join(c.get("locations", [])[:4]),
                 c.get("discovered_via", "seed"), c.get("discovered_at", "-")] for c in sorted(comps, key=lambda x: (x.get("tier", 3), x.get("name", "")))]),
        "",
        f"Total employers: {len(comps)}. Verified ATS boards: {sum(1 for c in comps if c.get('ats_verified'))}.",
        "",
    ]
    if db.get("discovered_companies"):
        lines += ["## Discovery log", ""]
        lines.append(_table(["Date", "Company", "Via", "Domain"], [[(d.get("at") or "")[:10], d.get("name"), d.get("via"), d.get("domain") or "unknown"] for d in db["discovered_companies"]]))
        lines.append("")
    return "\n".join(lines)


def render_metrics(db: dict, queries_reg: dict, sources_reg: dict) -> str:
    jobs = verified_jobs(db, include_seed=False)
    ov = _overall(db)
    tiers = Counter(j.get("rank_tier", 5) for j in jobs)
    sponsorship = Counter(j.get("sponsorship") for j in jobs)
    arrangement = Counter(j.get("work_arrangement") for j in jobs)
    cities = Counter(j.get("city") or "Unknown" for j in jobs)
    lines = [
        "# Metrics",
        "",
        "All metrics are computed from `data/db.json`.",
        "",
        "## Overall",
        "",
        _table(["Metric", "Value"], [
            ["Verified unique jobs", ov["verified_unique"]],
            ["New jobs added through the pipeline", ov["new_verified"]],
            ["Strong open jobs (score >= threshold, tier <= 3, entry level)", ov["strong_open_jobs"]],
            ["Rejected false positives", ov["rejected_false_positives"]],
            ["Candidate attempts", ov["candidate_attempts"]],
            ["Overall candidate valid rate", _pct(sum(s.get("valid", 0) for s in db.get("source_stats", {}).values()), sum(s.get("attempts", 0) for s in db.get("source_stats", {}).values()))],
            ["Seed roles loaded", ov["seed_count"]],
            ["Runs logged", ov["runs"]],
            ["Alerts raised", ov["alerts"]],
        ]),
        "",
        "## Ranking tiers",
        "",
        _table(["Tier", "Meaning", "Jobs"], [
            [1, "Fresh exact entry-level technology match", tiers.get(1, 0)],
            [2, "Fresh graduate or intern technology role", tiers.get(2, 0)],
            [3, "Fresh 0 to 1 year technical role", tiers.get(3, 0)],
            [4, "Strong technical role with unclear experience", tiers.get(4, 0)],
            [5, "Older but still-open relevant role", tiers.get(5, 0)],
        ]),
        "",
        "## Sponsorship intelligence",
        "",
        _table(["Category", "Jobs"], [[k, v] for k, v in sponsorship.most_common()]),
        "",
        "## Work arrangement",
        "",
        _table(["Arrangement", "Jobs"], [[k, v] for k, v in arrangement.most_common()]),
        "",
        "## Jobs by location",
        "",
        _table(["City or area", "Jobs"], [[k, v] for k, v in cities.most_common(15)]),
        "",
        "## Source scoreboard",
        "",
    ]
    srows = []
    for sid, st in sorted(db.get("source_stats", {}).items(), key=lambda kv: (kv[1].get("new", 0), kv[1].get("valid", 0), kv[1].get("attempts", 0)), reverse=True):
        srows.append([sid, st.get("attempts", 0), st.get("valid", 0), st.get("duplicates", 0), st.get("false_positives", 0), st.get("new", 0),
                      _pct(st.get("entry_yes", 0), st.get("attempts", 0)), _pct(st.get("tech_yes", 0), st.get("attempts", 0)), _pct(st.get("sponsor_positive", 0), st.get("attempts", 0)), _rate(st, "valid")])
    lines.append(_table(["Source", "Found", "Valid", "Duplicates", "False positives", "New", "Entry accuracy", "Tech relevance", "Sponsorship relevance", "Precision"], srows) if srows else "No source statistics yet.")
    lines += ["", "## Query scoreboard", ""]
    qrows = []
    for qid, st in sorted(db.get("query_stats", {}).items(), key=lambda kv: (kv[1].get("new", 0), kv[1].get("valid", 0)), reverse=True):
        q = next((x for x in queries_reg.get("queries", []) if x["id"] == qid), {})
        qrows.append([qid, truncate(q.get("query", ""), 60), q.get("status", "active"), st.get("runs", 0), st.get("attempts", 0), st.get("valid", 0), st.get("duplicates", 0), st.get("false_positives", 0), st.get("new", 0),
                      _pct(st.get("entry_yes", 0), st.get("attempts", 0)), _pct(st.get("tech_yes", 0), st.get("attempts", 0)), _rate(st, "valid")])
    lines.append(_table(["Query", "Text", "Status", "Runs", "Found", "Valid", "Duplicates", "False positives", "New", "Entry accuracy", "Tech relevance", "Precision"], qrows) if qrows else "No query statistics yet.")
    lines += ["", "## Daily trend", ""]
    days = sorted({(j.get("first_seen") or "")[:10] for j in jobs} | {(r.get("started_at") or "")[:10] for r in db.get("runs", [])})
    trows = []
    for d in days:
        dj = [j for j in jobs if (j.get("first_seen") or "")[:10] == d]
        dr = [r for r in db.get("runs", []) if (r.get("started_at") or "")[:10] == d]
        trows.append([d, len(dr), sum(r.get("found", 0) for r in dr), len(dj), sum(1 for j in dj if is_strong_alert(j)), sum(r.get("rejected", 0) + r.get("unverified", 0) for r in dr), sum(r.get("duplicates", 0) for r in dr)])
    lines.append(_table(["Date", "Runs", "Candidates", "New verified", "Strong", "False positives", "Duplicates"], trows) if trows else "No runs yet.")
    lines.append("")
    return "\n".join(lines)


def render_experiments(db: dict) -> str:
    lines = [
        "# Experiments",
        "",
        "Each experiment states a hypothesis and the measured result. New experiments are appended by the pipeline or by hand in `data/db.json`.",
        "",
    ]
    exps = db.get("experiments", [])
    if exps:
        lines.append(_table(["Date", "Experiment", "Hypothesis", "Result", "Status"], [[(e.get("at") or "")[:10], e.get("name"), e.get("hypothesis"), e.get("result"), e.get("status", "done")] for e in exps]))
    else:
        lines.append("No experiments logged yet.")
    lines += [
        "",
        "## Standing experiments",
        "",
        "- Compare LinkedIn guest search with direct ATS watchlists for new-job discovery speed and precision.",
        "- Test whether aggregator cards resolve to the original ATS posting through requisition IDs.",
        "- Test Workday employers for graduate roles without hitting rate limits.",
        "- Test whether 2 hour windows find enough new jobs or whether 12 hours is the better default for low-volume queries.",
        "- Test IrishJobs.ie and Jobs.ie manual submissions for parser success.",
        "",
    ]
    return "\n".join(lines)


def render_knowledge(db: dict) -> str:
    lines = [KNOWLEDGE_BASE, "", "## Measured insights", ""]
    insights = db.get("insights", [])
    if insights:
        for i in insights[-60:]:
            lines.append(f"- {(i.get('at') or '')[:10]} [{i.get('kind', 'learning')}] {i.get('text')}")
    else:
        lines.append("- No measured insights yet. Run the pipeline and journal to populate this list.")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Write all journal files
# ---------------------------------------------------------------------------
def write_journal(root: str, db: dict, profile: dict, settings: dict, companies_reg: dict, sources_reg: dict, queries_reg: dict, day: str | None = None) -> list[str]:
    day = day or now_utc().strftime("%Y-%m-%d")
    written = []

    def write(rel: str, content: str):
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.rstrip() + "\n")
        written.append(rel)

    write("README.md", render_readme(db, companies_reg, sources_reg, queries_reg, profile, settings))
    write(f"daily/{day}.md", render_daily(db, day, companies_reg, sources_reg, queries_reg))
    write(f"jobs/{day}.md", render_jobs_day(db, day))
    write("sources.md", render_sources(db, sources_reg))
    write("queries.md", render_queries(db, queries_reg))
    write("companies.md", render_companies(db, companies_reg))
    write("metrics.md", render_metrics(db, queries_reg, sources_reg))
    write("experiments.md", render_experiments(db))
    write("knowledge/job-search.md", render_knowledge(db))
    write(f"reports/daily/{day}.md", render_daily_report(db, day, companies_reg, sources_reg, queries_reg))
    return written


def git_commit(root: str, message: str, log=print) -> bool:
    """Commit changes if root is a git repository with changes. Returns True if a commit was made."""
    if not os.path.isdir(os.path.join(root, ".git")):
        return False
    try:
        st = subprocess.run(["git", "-C", root, "status", "--porcelain"], capture_output=True, text=True, timeout=20)
        if not st.stdout.strip():
            return False
        subprocess.run(["git", "-C", root, "add", "-A"], check=True, capture_output=True, text=True, timeout=30)
        cp = subprocess.run(["git", "-C", root, "commit", "-m", message], capture_output=True, text=True, timeout=30)
        if cp.returncode != 0:
            log("git commit failed: " + (cp.stderr or cp.stdout).strip()[:200])
            return False
        return True
    except Exception as e:
        log(f"git commit skipped: {e}")
        return False
