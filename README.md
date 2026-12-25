# ireland-tech-job-radar

Job search intelligence log for **Priyanshu (Pre) Maurya**.

Pre is an Irish MSc Financial Technology graduate (University of Galway, December 2026) with a BEng in Computer Engineering from Mumbai and no work experience. This repo finds graduate and entry-level technology work across the Republic of Ireland, verifies each job, filters out noise, scores the fit, removes duplicates and keeps a permanent daily journal.

## Mission

- Find every relevant technology job discoverable in Ireland, with maximum coverage and minimum false positives.
- Cover the whole Republic of Ireland, plus Ireland-wide remote and Ireland-based hybrid roles.
- Keep only roles suited to a 0 to 1 year graduate: graduate, intern, junior, entry level, associate, Engineer I, early career.
- Verify every job on the employer or ATS page before reporting it.
- Never apply for Pre. The repo only discovers, verifies, scores and reports.

## Current snapshot

| Metric | Value |
| --- | --- |
| Last cycle | 2026-12-25T23:24:24Z |
| Journal date | 2026-12-25 |
| Verified unique jobs (new to this repo) | 45 |
| Strong open jobs | 8 |
| Rejected false positives | 128 |
| Candidate attempts | 1001 |
| Seed roles loaded | 353 |
| Runs logged | 20 |

## Commands

All commands use Python 3.10+ and the standard library only. Run them from the repo root.

```bash
# Submit one candidate (fetches page, verifies, scores, dedupes, updates the journal)
python3 radar.py submit --company "Stripe" --title "Software Engineer, New Grad" --location "Dublin, Ireland" --url "https://job-boards.greenhouse.io/stripe/jobs/8130881" --source linkedin-guest

# Submit a JSON file with one job or a list of jobs
python3 radar.py submit --file candidates/example.json

# Sweep LinkedIn guest search with the registered queries (default windows 2h, 12h, 24h)
python3 radar.py sweep --source linkedin --window-hours 24 --max-results 5

# Sweep one query or one query group
python3 radar.py sweep --source linkedin --query linkedin-graduate-software --window-hours 72

# Recheck known employers with verified ATS boards
python3 radar.py watch --company stripe --company dnb --company pinterest
python3 radar.py watch --all

# Report new verified jobs since today (newest first), or by rank
python3 radar.py report
python3 radar.py report --since 2026-12-24 --sort rank
python3 radar.py report --json --limit 20

# Query and source scoreboard, plus learning-loop tuning
python3 radar.py scoreboard
python3 radar.py tune

# Activate the exp-004 query arm for the current UTC hour (odd = arm A, even = arm B)
python3 radar.py arm
python3 radar.py arm --hour 1 --no-journal

# Import the seed database (maps platform to source and ats, last_checked to updated, application_status to status)
python3 radar.py import-seed data/seed-db.json
python3 radar.py import-seed /mnt/archil/buffy/work/job-intel/db.json

# Rebuild all journal files, or verify one stored job again
python3 radar.py journal
python3 radar.py verify <job-id>
```

## How to submit candidates

Send any of these to the pipeline. The URL is the only required field.

1. One-line CLI call:

```bash
python3 radar.py submit --company "Dun & Bradstreet" --title "Graduate Software Engineer" --location "Dublin, Ireland" --url "https://ie.linkedin.com/jobs/view/graduate-software-engineer-at-dun-bradstreet-4502892147" --source linkedin-guest --query-id exp-004-arm-a --arm A
```

2. JSON file (`candidates/example.json`), one object or a list:

```json
{
  "company": "Dun & Bradstreet",
  "title": "Graduate Software Engineer",
  "location": "Dublin, Ireland",
  "url": "https://ie.linkedin.com/jobs/view/graduate-software-engineer-at-dun-bradstreet-4502892147",
  "source": "linkedin-guest",
  "source_platform": "LinkedIn",
  "query_id": "linkedin-graduate-software"
}
```

Accepted fields: `company`, `title`, `location`, `url` (required), `source`, `source_platform`, `query_id`, `arm`, `caveats`, `posted_hint`. Use `query_id` from `data/queries.json` or pass `--query-id` and `--arm A` or `--arm B` on the CLI, or `query_id` and `arm` in JSON, so the scoreboard and daily report compare exp-004 arms and show the query id. The pipeline then:

1. Fetches the page. For aggregator links it tries to resolve the original employer or ATS posting through the company registry, requisition IDs or external apply links.
2. Verifies the job is live, in the Republic of Ireland, a technology role, and entry-level suitable. It reads the description, not the board label.
3. Extracts experience, job type, dates, salary, technologies and sponsorship evidence.
4. Scores the match from 0 to 1 and assigns a rank tier from 1 to 5.
5. Dedupes by ATS ID, requisition ID, URL, employer plus title plus city and fuzzy title. The original employer or ATS page is canonical.
6. Updates `data/db.json`, writes the journal files and the daily report, and commits if the repo is a git clone. It prints an alert at once for a strong new job.

Hard rules: a missing posting date stays unknown and is never ranked as a new or fresh role; a role must be in the Republic of Ireland or Ireland-based remote; genuine 2+ years experience is rejected even if the label says junior; agency ads that hide the employer are rejected; never apply to anything and never contact an employer. Only new or materially changed roles are reported.

## Query arms (exp-004)

The 2-hourly workflow alternates arms by UTC hour. Odd UTC hours activate arm A, the top ATS bundle query for Greenhouse, Lever, Ashby, SmartRecruiters and Workable with Ireland graduate or junior terms. Even UTC hours activate arm B, one broad Dublin query and one broad Galway, Cork, Limerick or Waterford query. The scheduled workflow runs hourly so each arm gets one run every two hours. `python3 radar.py arm` writes `data/active-arm.json` and logs the active arm. Every verified job records the arm from its query id or candidate file, and `scoreboard` compares arms.

Set `RADAR_ALERT_WEBHOOK` to a Slack, Discord or ntfy webhook URL to push strong alerts out of the terminal. The value stays in the environment, never in the repo.

## Journal files

- [daily/](daily/): one file per day with sources, searches, discovered jobs, unique jobs, verified jobs, false positives, best sources, best queries, companies discovered, jobs worth applying to, what worked, what failed, what changed and what to test next.
- [jobs/](jobs/): verified jobs discovered that day, newest first, with every required field.
- [sources.md](sources.md): living source registry with measured performance.
- [queries.md](queries.md): query registry, grouped, with performance and tuning status.
- [companies.md](companies.md): employer registry, ATS, tier and Irish locations.
- [metrics.md](metrics.md): overall metrics, source and query scoreboard, ranking tiers and daily trend.
- [experiments.md](experiments.md): tests run and results.
- [knowledge/job-search.md](knowledge/job-search.md): durable rules and learnings.
- [reports/daily/](reports/daily/): one progress report per day with the 11 fixed sections, badges, emoji and tables. Green marks new or success, blue marks open, amber marks a warning and red marks a failure.

## Data model

`data/db.json` stores verified jobs, rejected candidates, submissions, runs, query stats, source stats, alerts, tuning log and experiments. Each job record has:

`id`, `company`, `title`, `location`, `city`, `work_arrangement`, `experience_requirement`, `min_years`, `max_years`, `entry_level`, `exact_entry`, `job_type`, `posted_at`, `posted_date`, `posted_approx`, `closing_date`, `salary`, `technologies`, `skills`, `technical_relevance`, `sponsorship`, `sponsorship_evidence`, `work_authorisation`, `source_platform`, `discovery_platform`, `original_url`, `apply_url`, `discovery_url`, `canonical_id`, `req_ids`, `verification_timestamp`, `verified`, `match_score`, `score_breakdown`, `rank_tier`, `status`, `eligibility_notes`, `caveats`, `arm`, `posted_unknown`, `aliases`, `change_log`, `first_seen`, `last_seen`.

`data/queries.json`, `data/sources.json` and `data/companies.json` are the living registries. `data/db.json` is the operational database.

## Ranking

Match score weights: experience fit 0.22, graduate status 0.13, technical relevance 0.18, skills match 0.12, Ireland location 0.10, freshness 0.10, employer quality 0.05, sponsorship potential 0.05, progression 0.05.

Rank tiers:

1. Fresh exact entry-level technology match.
2. Fresh graduate or intern technology role.
3. Fresh 0 to 1 year technical role.
4. Strong technical role with unclear experience.
5. Older or still-open role with unknown posting date. Missing dates are never ranked as new or fresh.

`report` defaults to newest first, then entry-level fit, technical match, sponsorship potential and employer quality. `report --sort rank` uses the tier order above. Daily journals use the tier order.

## Latest verified jobs

| Score | Tier | Company | Title | Location | Arrangement | Experience | Job type | Posted | Sponsorship | Source | Original URL | Apply URL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.967 | 1 | Qualcomm | FY27 Intern - Software Engineering Internship 2027 - 6 months, Cork | Cork, IE | Onsite | Graduate / intern / junior | Internship | 2026-12-24 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/fy27-intern-software-engineering-internship-2027-6-months-cork-at-qualcomm-4417144574 | https://ie.linkedin.com/jobs/view/fy27-intern-software-engineering-internship-2027-6-months-cork-at-qualcomm-4417144574 |
| 0.934 | 1 | McKesson | Associate Software Engineer, Incentives | Cork, IE | Hybrid | 0-2 years (entry or graduate targeted) | Full-time (assumed) | 2026-12-24 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/associate-software-engineer-incentives-at-mckesson-4506166336 | https://ie.linkedin.com/jobs/view/associate-software-engineer-incentives-at-mckesson-4506166336 |
| 0.909 | 1 | Demonware | 2027 Summer Co-Ops - Software Development - Demonware (Dublin) | Dublin, Ireland | Onsite | Graduate or entry level (description) | Internship | 2026-12-23 | Sponsorship possible or unclear | Workday | https://xboxgaming.wd1.myworkdayjobs.com/External/job/Dublin/XMLNAME-2027-Summer-Co-Ops---Software-Development---Demonware--Dublin-_R028401 | https://xboxgaming.wd1.myworkdayjobs.com/External/job/Dublin/XMLNAME-2027-Summer-Co-Ops---Software-Development---Demonware--Dublin-_R028401 |
| 0.925 | 1 | Autodesk | Intern, Software Engineer | Dublin, IE | Onsite | Graduate / intern / junior | Internship | 2026-12-25 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/intern-software-engineer-at-autodesk-4497327019 | https://ie.linkedin.com/jobs/view/intern-software-engineer-at-autodesk-4497327019 |
| 0.933 | 1 | Honeywell Technologies | Intern Masters AI (m/f/d) | Dublin, IE | Onsite | Graduate / intern / junior | Internship | 2026-12-25 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/intern-masters-ai-m-f-d-at-honeywell-technologies-4490507938 | https://ie.linkedin.com/jobs/view/intern-masters-ai-m-f-d-at-honeywell-technologies-4490507938 |
| 0.913 | 1 | OpenText | Junior Technical Consultant - Cork | Cork, IE | Onsite | Entry level / associate | Full-time (assumed) | 2026-12-25 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/junior-technical-consultant-cork-at-opentext-4495740227 | https://ie.linkedin.com/jobs/view/junior-technical-consultant-cork-at-opentext-4495740227 |
| 0.847 | 1 | Aptiv | Enterprise Architect Analyst | Dublin 2, IE | Onsite | Graduate or entry level (description) | Full-time (assumed) | 2026-12-24 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/enterprise-architect-analyst-at-aptiv-4481591526 | https://ie.linkedin.com/jobs/view/enterprise-architect-analyst-at-aptiv-4481591526 |
| 0.835 | 2 | NNIT | POMS MES Engineer | Dublin, IE | Onsite | Graduate or entry level (description) | Full-time (assumed) | 2026-12-24 | Sponsorship possible or unclear | LinkedIn | https://ie.linkedin.com/jobs/view/poms-mes-engineer-at-nnit-4488228877 | https://ie.linkedin.com/jobs/view/poms-mes-engineer-at-nnit-4488228877 |

## Repo layout

```
radar.py                  CLI entry point
radar/                    pipeline modules (stdlib only)
config/                   profile and settings
data/                     db.json and living registries
reports/                  alerts and generated reports
candidates/               candidate submission examples
daily/ jobs/              daily journal and job lists
sources.md queries.md companies.md metrics.md experiments.md
knowledge/job-search.md  playbook and learnings
tests/                    unit tests for the filter rules
.github/workflows/        optional scheduled cycle
```

## Notes

- No credentials or secrets belong in this repo.
- The repo never submits an application.
- Numbers in the journal come from `data/db.json` and are regenerated; do not hand-edit generated files.
- The repo was seeded and run from the terminal with live Irish postings. See the first daily entry for the pilot record.
