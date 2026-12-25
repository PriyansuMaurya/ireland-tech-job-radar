# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 42 |
| New jobs added through the pipeline | 42 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 9 |
| Rejected false positives | 119 |
| Candidate attempts | 888 |
| Overall candidate valid rate | 35% |
| Seed roles loaded | 353 |
| Runs logged | 18 |
| Alerts raised | 13 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 8 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 15 |
| 5 | Older but still-open relevant role | 18 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 39 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 24 |
| Hybrid | 15 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 33 |
| Cork | 6 |
| Remote | 1 |
| Limerick | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 757 | 204 | 613 | 115 | 29 | 11% | 78% | 96% | 27% |
| greenhouse | 93 | 68 | 81 | 4 | 8 | 87% | 60% | 86% | 73% |
| lever | 23 | 23 | 20 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 13 | 13 | 11 | 0 | 2 | 54% | 54% | 54% | 100% |
| workday | 2 | 0 | 0 | 2 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 7 | 31 | 11 | 5 | 16 | 10 | 16% | 94% | 35% |
| linkedin-software-intern | software engineer intern | priority | 7 | 14 | 9 | 5 | 2 | 7 | 86% | 79% | 64% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 6 | 29 | 11 | 20 | 6 | 3 | 10% | 83% | 38% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 6 | 30 | 4 | 11 | 17 | 2 | 10% | 27% | 13% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 6 | 29 | 12 | 28 | 0 | 1 | 17% | 62% | 41% |
| linkedin-new-grad-software | new grad software engineer | active | 7 | 32 | 10 | 27 | 4 | 1 | 9% | 100% | 31% |
| linkedin-graduate-ai | graduate ai engineer | active | 6 | 26 | 8 | 22 | 3 | 1 | 23% | 88% | 31% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 6 | 29 | 6 | 24 | 4 | 1 | 14% | 76% | 21% |
| linkedin-graduate-tech-support | graduate technical support | active | 6 | 28 | 5 | 17 | 10 | 1 | 11% | 25% | 18% |
| linkedin-junior-it-support | junior IT support | low_priority | 6 | 19 | 4 | 18 | 0 | 1 | 16% | 37% | 21% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 6 | 16 | 3 | 12 | 3 | 1 | 6% | 94% | 19% |
| linkedin-early-career | early career software engineer | low_priority | 6 | 27 | 9 | 27 | 0 | 0 | 4% | 96% | 33% |
| linkedin-university-graduate | university graduate software | low_priority | 6 | 27 | 9 | 27 | 0 | 0 | 4% | 93% | 33% |
| linkedin-junior-developer | junior developer | low_priority | 6 | 24 | 8 | 24 | 0 | 0 | 8% | 92% | 33% |
| linkedin-junior-software | junior software engineer | low_priority | 6 | 25 | 8 | 25 | 0 | 0 | 4% | 96% | 32% |
| linkedin-trainee-developer | trainee software developer | low_priority | 6 | 26 | 8 | 26 | 0 | 0 | 12% | 88% | 31% |
| linkedin-graduate-programme | technology graduate programme | low_priority | 6 | 26 | 8 | 21 | 5 | 0 | 23% | 42% | 31% |
| linkedin-junior-cloud | junior cloud engineer | active | 6 | 18 | 7 | 18 | 0 | 0 | 6% | 94% | 39% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 6 | 20 | 7 | 18 | 2 | 0 | 25% | 90% | 35% |
| linkedin-associate-software | associate software engineer | low_priority | 6 | 25 | 7 | 25 | 0 | 0 | 4% | 100% | 28% |
| linkedin-software-engineer-i | software engineer I | low_priority | 6 | 26 | 7 | 26 | 0 | 0 | 4% | 100% | 27% |
| linkedin-graduate-devops | graduate devops engineer | low_priority | 6 | 18 | 6 | 18 | 0 | 0 | 6% | 94% | 33% |
| linkedin-junior-backend | junior backend developer | low_priority | 6 | 19 | 6 | 19 | 0 | 0 | 11% | 95% | 32% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 6 | 13 | 5 | 7 | 6 | 0 | 0% | 85% | 38% |
| linkedin-junior-security | junior security engineer | low_priority | 6 | 19 | 5 | 16 | 3 | 0 | 0% | 89% | 26% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 6 | 25 | 5 | 17 | 8 | 0 | 12% | 76% | 20% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 6 | 30 | 4 | 26 | 4 | 0 | 13% | 27% | 13% |
| linkedin-junior-test | junior test engineer | low_priority | 6 | 26 | 4 | 18 | 8 | 0 | 19% | 69% | 15% |
| linkedin-associate-data | associate data engineer | low_priority | 6 | 24 | 3 | 23 | 1 | 0 | 8% | 62% | 12% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 6 | 27 | 3 | 17 | 10 | 0 | 0% | 96% | 11% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 6 | 17 | 1 | 17 | 0 | 0 | 0% | 100% | 6% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 6 | 12 | 1 | 9 | 3 | 0 | 0% | 100% | 8% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 7 | 79 | 315 |
| 2026-12-25 | 6 | 450 | 7 | 2 | 42 | 392 |
