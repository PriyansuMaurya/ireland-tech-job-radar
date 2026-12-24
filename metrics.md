# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 18 |
| New jobs added through the pipeline | 18 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 4 |
| Rejected false positives | 5 |
| Candidate attempts | 31 |
| Overall candidate valid rate | 77% |
| Seed roles loaded | 353 |
| Runs logged | 6 |
| Alerts raised | 7 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 4 |
| 2 | Fresh graduate or intern technology role | 0 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 0 |
| 5 | Older but still-open relevant role | 14 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 17 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 9 |
| Hybrid | 8 |
| Remote | 1 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 15 |
| Remote | 1 |
| Cork | 1 |
| Limerick | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 16 | 10 | 4 | 4 | 8 | 69% | 100% | 100% | 62% |
| greenhouse | 9 | 8 | 2 | 1 | 6 | 100% | 89% | 89% | 89% |
| lever | 5 | 5 | 2 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 1 | 1 | 0 | 0 | 1 | 100% | 100% | 100% | 100% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-software-intern | software engineer intern | active | 1 | 5 | 5 | 0 | 0 | 5 | 100% | 100% | 100% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-graduate-software | graduate software engineer | active | 1 | 6 | 3 | 0 | 3 | 3 | 50% | 100% | 50% |
| linkedin-new-grad-software | new grad software engineer | active | 1 | 5 | 2 | 4 | 1 | 0 | 60% | 100% | 40% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 6 | 31 | 18 | 4 | 5 | 8 |
