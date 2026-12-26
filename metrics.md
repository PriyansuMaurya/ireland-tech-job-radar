# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 47 |
| New jobs added through the pipeline | 47 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 8 |
| Rejected false positives | 159 |
| Candidate attempts | 1249 |
| Overall candidate valid rate | 36% |
| Seed roles loaded | 353 |
| Runs logged | 24 |
| Alerts raised | 14 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 7 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 18 |
| 5 | Older but still-open relevant role | 21 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 44 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 29 |
| Hybrid | 15 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 35 |
| Cork | 8 |
| Limerick | 2 |
| Remote | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 1060 | 296 | 872 | 154 | 34 | 15% | 75% | 96% | 28% |
| greenhouse | 135 | 98 | 123 | 4 | 8 | 87% | 59% | 86% | 73% |
| lever | 32 | 32 | 29 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 19 | 19 | 17 | 0 | 2 | 53% | 53% | 53% | 100% |
| workday | 3 | 0 | 0 | 3 | 0 | 33% | 0% | 33% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 10 | 40 | 15 | 9 | 20 | 11 | 15% | 90% | 38% |
| linkedin-software-intern | software engineer intern | priority | 10 | 20 | 11 | 11 | 2 | 7 | 90% | 65% | 55% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 9 | 40 | 15 | 30 | 7 | 3 | 10% | 82% | 38% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 9 | 39 | 8 | 33 | 4 | 2 | 15% | 74% | 21% |
| linkedin-junior-it-support | junior IT support | low_priority | 9 | 29 | 8 | 26 | 1 | 2 | 17% | 48% | 28% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 9 | 22 | 7 | 17 | 3 | 2 | 9% | 86% | 32% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 9 | 41 | 5 | 15 | 24 | 2 | 15% | 32% | 12% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 9 | 42 | 18 | 41 | 0 | 1 | 19% | 62% | 43% |
| linkedin-new-grad-software | new grad software engineer | active | 10 | 41 | 13 | 36 | 4 | 1 | 10% | 95% | 32% |
| linkedin-graduate-ai | graduate ai engineer | active | 9 | 35 | 11 | 31 | 3 | 1 | 20% | 86% | 31% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 9 | 23 | 8 | 14 | 8 | 1 | 4% | 78% | 35% |
| linkedin-graduate-tech-support | graduate technical support | active | 9 | 36 | 6 | 23 | 12 | 1 | 17% | 25% | 17% |
| linkedin-university-graduate | university graduate software | low_priority | 9 | 37 | 13 | 37 | 0 | 0 | 8% | 86% | 35% |
| linkedin-junior-software | junior software engineer | low_priority | 9 | 34 | 12 | 34 | 0 | 0 | 6% | 91% | 35% |
| linkedin-junior-cloud | junior cloud engineer | active | 9 | 29 | 12 | 28 | 1 | 0 | 10% | 93% | 41% |
| linkedin-early-career | early career software engineer | low_priority | 9 | 37 | 12 | 37 | 0 | 0 | 8% | 89% | 32% |
| linkedin-graduate-programme | technology graduate programme | low_priority | 9 | 41 | 12 | 32 | 9 | 0 | 39% | 39% | 29% |
| linkedin-junior-developer | junior developer | low_priority | 9 | 33 | 11 | 33 | 0 | 0 | 9% | 88% | 33% |
| linkedin-graduate-devops | graduate devops engineer | low_priority | 9 | 30 | 11 | 27 | 3 | 0 | 10% | 90% | 37% |
| linkedin-trainee-developer | trainee software developer | low_priority | 9 | 34 | 11 | 34 | 0 | 0 | 15% | 82% | 32% |
| linkedin-associate-software | associate software engineer | low_priority | 9 | 34 | 10 | 34 | 0 | 0 | 6% | 94% | 29% |
| linkedin-software-engineer-i | software engineer I | low_priority | 9 | 35 | 10 | 35 | 0 | 0 | 6% | 94% | 29% |
| linkedin-junior-backend | junior backend developer | low_priority | 9 | 24 | 9 | 24 | 0 | 0 | 12% | 92% | 38% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 9 | 30 | 8 | 28 | 2 | 0 | 23% | 87% | 27% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 9 | 35 | 7 | 22 | 13 | 0 | 14% | 66% | 20% |
| linkedin-junior-test | junior test engineer | low_priority | 9 | 37 | 7 | 27 | 10 | 0 | 27% | 59% | 19% |
| linkedin-junior-security | junior security engineer | low_priority | 9 | 30 | 6 | 24 | 6 | 0 | 3% | 87% | 20% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 9 | 38 | 6 | 26 | 12 | 0 | 5% | 92% | 16% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 9 | 43 | 5 | 37 | 6 | 0 | 23% | 30% | 12% |
| linkedin-associate-data | associate data engineer | low_priority | 9 | 33 | 4 | 32 | 1 | 0 | 9% | 64% | 12% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 9 | 23 | 4 | 23 | 0 | 0 | 4% | 96% | 17% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 9 | 15 | 1 | 12 | 3 | 0 | 7% | 93% | 7% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 5 | 79 | 315 |
| 2026-12-25 | 8 | 563 | 10 | 3 | 51 | 490 |
| 2026-12-26 | 4 | 248 | 2 | 0 | 31 | 209 |
