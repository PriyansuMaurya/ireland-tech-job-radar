# Job search knowledge base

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


## Measured insights

- 2026-12-24 [source] LinkedIn guest search returned Republic of Ireland cards with location=Ireland and no geoId. Adding geoId=104738154 returned Northern Ireland and UK jobs, so the adapter omits geoId.
- 2026-12-24 [dedupe] LinkedIn card titles can differ from the employer ATS title (Graduate Software Engineer on LinkedIn vs Associate Software Engineer R-20349 on Lever). Requisition IDs and known ATS boards resolved the original and kept one record.
- 2026-12-24 [dedupe] Fuzzy title dedupe first merged Associate AI Software Engineer into Associate Software Engineer. It now uses token overlap only, so distinct AI, data and software roles stay separate while requisition IDs still merge true duplicates.
- 2026-12-24 [filters] Job-radar reposts can appear on LinkedIn as if they were employers. Descriptions that say they only track postings are rejected as scraped aggregator posts; the real employer must be found separately.
- 2026-12-24 [pilot] Dun & Bradstreet, Qualcomm, eBay, Demonware, Analog Devices and Canonical all posted fresh 23 December 2026 roles that match a 0 to 1 year graduate profile.
- 2026-12-24 [strategy] ATS watchlists give cleaner canonical URLs, exact posting dates and full descriptions than aggregator pages. Prioritise watchlists for employers with verified boards and use LinkedIn for discovery.
- 2026-12-24 [verification] Original pages can show older dates or missing dates than the LinkedIn card. Qualcomm's original posting date is 2026-06-11, Canonical's is 2025-11-28 and the eBay page shows no date. Replacing the link also corrects the freshness rank and stops reposts being treated as new.
- 2026-12-24 [source] eBay blocks direct requests from this VM with HTTP 403 and Foxit returns HTTP 404 on Lever direct requests, while read_url reads both pages. Keep the verified snapshot route and record it in verification.verified_via.
- 2026-12-24 [tuning] query:linkedin-software-intern active -> priority (precision 0.75 with 6 new jobs)
- 2026-12-24 [tuning] query:linkedin-junior-data-analyst active -> low_priority (precision 0.20 over 15 candidates with 0 new); query:linkedin-graduate-qa active -> low_priority (precision 0.29 over 14 candidates with 0 new); query:linkedin-junior-test active -> low_priority (precision 0.21 over 14 candidates with 0 new); query:linkedin-associate-data active -> low_priority (precision 0.17 over 12 candidates with 0 new); query:linkedin-graduate-fullstack active -> low_priority (precision 0.17 over 6 candidates with 0 new); query:linkedin-junior-frontend active -> low_priority (precision 0.12 over 8 candidates with 0 new); query:linkedin-junior-it-support active -> low_priority (precision 0.18 over 11 candidates with 0 new); query:linkedin-graduate-fintech active -> low_priority (precision 0.15 over 13 candidates with 0 new)
- 2026-12-25 [tuning] query:linkedin-junior-ml active -> low_priority (precision 0.29 over 14 candidates with 0 new)
- 2026-12-25 [tuning] query:linkedin-junior-developer active -> low_priority (precision 0.26 over 19 candidates with 0 new); query:linkedin-junior-software active -> low_priority (precision 0.25 over 20 candidates with 0 new); query:linkedin-graduate-devops active -> low_priority (precision 0.27 over 15 candidates with 0 new); query:linkedin-junior-security active -> low_priority (precision 0.24 over 17 candidates with 0 new); query:linkedin-associate-software active -> low_priority (precision 0.25 over 20 candidates with 0 new); query:linkedin-software-engineer-i active -> low_priority (precision 0.24 over 21 candidates with 0 new); query:linkedin-junior-backend active -> low_priority (precision 0.27 over 15 candidates with 0 new); query:linkedin-trainee-developer active -> low_priority (precision 0.24 over 21 candidates with 0 new); query:linkedin-early-career active -> low_priority (precision 0.27 over 22 candidates with 0 new); query:linkedin-university-graduate active -> low_priority (precision 0.27 over 22 candidates with 0 new); query:linkedin-graduate-programme active -> low_priority (precision 0.24 over 21 candidates with 0 new)
