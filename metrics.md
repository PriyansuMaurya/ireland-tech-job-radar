# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 14 |
| New jobs added through the pipeline | 14 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 7 |
| Rejected false positives | 5 |
| Candidate attempts | 27 |
| Overall candidate valid rate | 74% |
| Seed roles loaded | 0 |
| Runs logged | 4 |
| Alerts raised | 7 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 7 |
| 2 | Fresh graduate or intern technology role | 0 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 1 |
| 5 | Older but still-open relevant role | 6 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 14 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 7 |
| Hybrid | 6 |
| Remote | 1 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 13 |
| Cork | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 16 | 10 | 4 | 4 | 8 | 69% | 100% | 100% | 62% |
| greenhouse | 7 | 6 | 2 | 1 | 4 | 100% | 86% | 100% | 86% |
| lever | 4 | 4 | 2 | 0 | 2 | 100% | 100% | 100% | 100% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-software-intern | software engineer intern | active | 1 | 5 | 5 | 0 | 0 | 5 | 100% | 100% | 100% |
| linkedin-graduate-software | graduate software engineer | active | 1 | 6 | 3 | 0 | 3 | 3 | 50% | 100% | 50% |
| linkedin-new-grad-software | new grad software engineer | active | 1 | 5 | 2 | 4 | 1 | 0 | 60% | 100% | 40% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 4 | 27 | 14 | 7 | 5 | 8 |
