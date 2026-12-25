# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 45 |
| New jobs added through the pipeline | 45 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 8 |
| Rejected false positives | 128 |
| Candidate attempts | 1001 |
| Overall candidate valid rate | 37% |
| Seed roles loaded | 353 |
| Runs logged | 20 |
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
| linkedin-guest | 851 | 252 | 695 | 124 | 32 | 13% | 79% | 97% | 30% |
| greenhouse | 107 | 78 | 95 | 4 | 8 | 87% | 60% | 86% | 73% |
| lever | 26 | 26 | 23 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 15 | 15 | 13 | 0 | 2 | 53% | 53% | 53% | 100% |
| workday | 2 | 0 | 0 | 2 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 8 | 32 | 12 | 6 | 16 | 10 | 16% | 94% | 38% |
| linkedin-software-intern | software engineer intern | priority | 8 | 17 | 10 | 8 | 2 | 7 | 88% | 71% | 59% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 7 | 34 | 14 | 24 | 7 | 3 | 12% | 85% | 41% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 7 | 34 | 8 | 28 | 4 | 2 | 15% | 79% | 24% |
| linkedin-junior-it-support | junior IT support | low_priority | 7 | 24 | 8 | 22 | 0 | 2 | 17% | 46% | 33% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 7 | 35 | 5 | 13 | 20 | 2 | 11% | 37% | 14% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 7 | 34 | 16 | 33 | 0 | 1 | 18% | 65% | 47% |
| linkedin-new-grad-software | new grad software engineer | active | 8 | 33 | 11 | 28 | 4 | 1 | 9% | 100% | 33% |
| linkedin-graduate-ai | graduate ai engineer | active | 7 | 27 | 9 | 23 | 3 | 1 | 22% | 89% | 33% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 7 | 18 | 7 | 10 | 7 | 1 | 0% | 89% | 39% |
| linkedin-graduate-tech-support | graduate technical support | active | 7 | 29 | 5 | 18 | 10 | 1 | 10% | 24% | 17% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 7 | 17 | 4 | 13 | 3 | 1 | 6% | 94% | 24% |
| linkedin-graduate-programme | technology graduate programme | low_priority | 7 | 31 | 11 | 25 | 6 | 0 | 32% | 45% | 35% |
| linkedin-junior-cloud | junior cloud engineer | active | 7 | 23 | 10 | 23 | 0 | 0 | 9% | 96% | 43% |
| linkedin-early-career | early career software engineer | low_priority | 7 | 28 | 10 | 28 | 0 | 0 | 4% | 96% | 36% |
| linkedin-university-graduate | university graduate software | low_priority | 7 | 28 | 10 | 28 | 0 | 0 | 4% | 93% | 36% |
| linkedin-junior-developer | junior developer | low_priority | 7 | 25 | 9 | 25 | 0 | 0 | 8% | 92% | 36% |
| linkedin-junior-software | junior software engineer | low_priority | 7 | 26 | 9 | 26 | 0 | 0 | 4% | 96% | 35% |
| linkedin-graduate-devops | graduate devops engineer | low_priority | 7 | 23 | 9 | 22 | 1 | 0 | 9% | 96% | 39% |
| linkedin-trainee-developer | trainee software developer | low_priority | 7 | 27 | 9 | 27 | 0 | 0 | 11% | 89% | 33% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 7 | 25 | 8 | 23 | 2 | 0 | 24% | 92% | 32% |
| linkedin-associate-software | associate software engineer | low_priority | 7 | 26 | 8 | 26 | 0 | 0 | 4% | 100% | 31% |
| linkedin-software-engineer-i | software engineer I | low_priority | 7 | 27 | 8 | 27 | 0 | 0 | 4% | 100% | 30% |
| linkedin-junior-backend | junior backend developer | low_priority | 7 | 20 | 7 | 20 | 0 | 0 | 10% | 95% | 35% |
| linkedin-junior-security | junior security engineer | low_priority | 7 | 24 | 6 | 20 | 4 | 0 | 0% | 92% | 25% |
| linkedin-junior-test | junior test engineer | low_priority | 7 | 31 | 6 | 23 | 8 | 0 | 23% | 65% | 19% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 7 | 32 | 6 | 22 | 10 | 0 | 3% | 97% | 19% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 7 | 35 | 5 | 31 | 4 | 0 | 17% | 34% | 14% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 7 | 26 | 5 | 17 | 9 | 0 | 15% | 73% | 19% |
| linkedin-associate-data | associate data engineer | low_priority | 7 | 29 | 4 | 28 | 1 | 0 | 7% | 69% | 14% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 7 | 18 | 2 | 18 | 0 | 0 | 0% | 100% | 11% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 7 | 13 | 1 | 10 | 3 | 0 | 0% | 100% | 8% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 5 | 79 | 315 |
| 2026-12-25 | 8 | 563 | 10 | 3 | 51 | 490 |
