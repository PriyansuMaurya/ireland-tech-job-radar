# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 45 |
| New jobs added through the pipeline | 45 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 8 |
| Rejected false positives | 138 |
| Candidate attempts | 1094 |
| Overall candidate valid rate | 37% |
| Seed roles loaded | 353 |
| Runs logged | 22 |
| Alerts raised | 14 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 7 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 16 |
| 5 | Older but still-open relevant role | 21 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 42 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 27 |
| Hybrid | 15 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 35 |
| Cork | 7 |
| Remote | 1 |
| Limerick | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 925 | 273 | 759 | 134 | 32 | 14% | 77% | 97% | 30% |
| greenhouse | 121 | 88 | 109 | 4 | 8 | 87% | 60% | 86% | 73% |
| lever | 29 | 29 | 26 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 17 | 17 | 15 | 0 | 2 | 53% | 53% | 53% | 100% |
| workday | 2 | 0 | 0 | 2 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 9 | 35 | 13 | 8 | 17 | 10 | 14% | 91% | 37% |
| linkedin-software-intern | software engineer intern | priority | 9 | 19 | 11 | 10 | 2 | 7 | 89% | 68% | 58% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 8 | 35 | 14 | 25 | 7 | 3 | 11% | 83% | 40% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 8 | 35 | 8 | 29 | 4 | 2 | 14% | 77% | 23% |
| linkedin-junior-it-support | junior IT support | low_priority | 8 | 27 | 8 | 24 | 1 | 2 | 15% | 48% | 30% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 8 | 36 | 5 | 14 | 20 | 2 | 11% | 36% | 14% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 8 | 37 | 17 | 36 | 0 | 1 | 19% | 65% | 46% |
| linkedin-new-grad-software | new grad software engineer | active | 9 | 36 | 12 | 31 | 4 | 1 | 8% | 97% | 33% |
| linkedin-graduate-ai | graduate ai engineer | active | 8 | 30 | 10 | 26 | 3 | 1 | 20% | 87% | 33% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 8 | 19 | 8 | 11 | 7 | 1 | 0% | 89% | 42% |
| linkedin-graduate-tech-support | graduate technical support | active | 8 | 31 | 5 | 19 | 11 | 1 | 16% | 23% | 16% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 8 | 18 | 5 | 14 | 3 | 1 | 6% | 94% | 28% |
| linkedin-junior-cloud | junior cloud engineer | active | 8 | 25 | 12 | 25 | 0 | 0 | 8% | 96% | 48% |
| linkedin-graduate-devops | graduate devops engineer | low_priority | 8 | 26 | 11 | 25 | 1 | 0 | 8% | 96% | 42% |
| linkedin-early-career | early career software engineer | low_priority | 8 | 32 | 11 | 32 | 0 | 0 | 6% | 91% | 34% |
| linkedin-university-graduate | university graduate software | low_priority | 8 | 32 | 11 | 32 | 0 | 0 | 6% | 88% | 34% |
| linkedin-graduate-programme | technology graduate programme | low_priority | 8 | 36 | 11 | 28 | 8 | 0 | 42% | 39% | 31% |
| linkedin-junior-developer | junior developer | low_priority | 8 | 28 | 10 | 28 | 0 | 0 | 7% | 89% | 36% |
| linkedin-junior-software | junior software engineer | low_priority | 8 | 29 | 10 | 29 | 0 | 0 | 3% | 93% | 34% |
| linkedin-trainee-developer | trainee software developer | low_priority | 8 | 30 | 10 | 30 | 0 | 0 | 13% | 83% | 33% |
| linkedin-associate-software | associate software engineer | low_priority | 8 | 29 | 9 | 29 | 0 | 0 | 3% | 97% | 31% |
| linkedin-software-engineer-i | software engineer I | low_priority | 8 | 30 | 9 | 30 | 0 | 0 | 3% | 97% | 30% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 8 | 27 | 8 | 25 | 2 | 0 | 22% | 89% | 30% |
| linkedin-junior-backend | junior backend developer | low_priority | 8 | 21 | 8 | 21 | 0 | 0 | 10% | 95% | 38% |
| linkedin-junior-security | junior security engineer | low_priority | 8 | 25 | 6 | 21 | 4 | 0 | 0% | 92% | 24% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 8 | 30 | 6 | 20 | 10 | 0 | 13% | 73% | 20% |
| linkedin-junior-test | junior test engineer | low_priority | 8 | 33 | 6 | 23 | 10 | 0 | 27% | 61% | 18% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 8 | 33 | 6 | 23 | 10 | 0 | 3% | 94% | 18% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 8 | 38 | 5 | 32 | 6 | 0 | 21% | 32% | 13% |
| linkedin-associate-data | associate data engineer | low_priority | 8 | 30 | 4 | 29 | 1 | 0 | 7% | 67% | 13% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 8 | 19 | 3 | 19 | 0 | 0 | 0% | 100% | 16% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 8 | 14 | 1 | 11 | 3 | 0 | 0% | 100% | 7% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 5 | 79 | 315 |
| 2026-12-25 | 8 | 563 | 10 | 3 | 51 | 490 |
| 2026-12-26 | 2 | 93 | 0 | 0 | 10 | 80 |
