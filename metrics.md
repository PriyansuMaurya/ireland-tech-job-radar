# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 35 |
| New jobs added through the pipeline | 35 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 8 |
| Rejected false positives | 78 |
| Candidate attempts | 438 |
| Overall candidate valid rate | 42% |
| Seed roles loaded | 353 |
| Runs logged | 12 |
| Alerts raised | 11 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 7 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 10 |
| 5 | Older but still-open relevant role | 17 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 32 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 19 |
| Hybrid | 13 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 27 |
| Cork | 5 |
| Remote | 1 |
| Limerick | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 365 | 126 | 269 | 74 | 22 | 12% | 80% | 95% | 35% |
| greenhouse | 51 | 38 | 39 | 4 | 8 | 88% | 63% | 86% | 75% |
| lever | 14 | 14 | 11 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 7 | 7 | 5 | 0 | 2 | 57% | 57% | 57% | 100% |
| workday | 1 | 0 | 0 | 1 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 4 | 16 | 7 | 0 | 9 | 7 | 19% | 100% | 44% |
| linkedin-software-intern | software engineer intern | priority | 4 | 10 | 7 | 3 | 1 | 6 | 80% | 90% | 70% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 3 | 15 | 3 | 2 | 11 | 2 | 7% | 20% | 20% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 3 | 15 | 8 | 14 | 0 | 1 | 20% | 73% | 53% |
| linkedin-new-grad-software | new grad software engineer | active | 4 | 17 | 7 | 14 | 2 | 1 | 18% | 100% | 41% |
| linkedin-graduate-ai | graduate ai engineer | active | 3 | 12 | 5 | 9 | 2 | 1 | 33% | 83% | 42% |
| linkedin-associate-solutions | associate solutions engineer | active | 3 | 14 | 5 | 9 | 4 | 1 | 14% | 86% | 36% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 3 | 15 | 4 | 11 | 3 | 1 | 13% | 73% | 27% |
| linkedin-graduate-tech-support | graduate technical support | active | 3 | 13 | 4 | 6 | 6 | 1 | 8% | 38% | 31% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 3 | 8 | 2 | 5 | 2 | 1 | 0% | 100% | 25% |
| linkedin-trainee-developer | trainee software developer | active | 3 | 11 | 5 | 11 | 0 | 0 | 9% | 91% | 45% |
| linkedin-early-career | early career software engineer | active | 3 | 12 | 5 | 12 | 0 | 0 | 0% | 100% | 42% |
| linkedin-university-graduate | university graduate software | active | 3 | 12 | 5 | 12 | 0 | 0 | 0% | 92% | 42% |
| linkedin-graduate-programme | technology graduate programme | active | 3 | 11 | 5 | 8 | 3 | 0 | 18% | 55% | 45% |
| linkedin-junior-developer | junior developer | active | 3 | 9 | 4 | 9 | 0 | 0 | 0% | 100% | 44% |
| linkedin-junior-software | junior software engineer | active | 3 | 10 | 4 | 10 | 0 | 0 | 0% | 100% | 40% |
| linkedin-junior-cloud | junior cloud engineer | active | 3 | 9 | 4 | 9 | 0 | 0 | 0% | 100% | 44% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 3 | 14 | 4 | 8 | 6 | 0 | 21% | 79% | 29% |
| linkedin-junior-ml | junior machine learning engineer | active | 3 | 11 | 4 | 9 | 2 | 0 | 27% | 91% | 36% |
| linkedin-associate-software | associate software engineer | active | 3 | 10 | 4 | 10 | 0 | 0 | 0% | 100% | 40% |
| linkedin-software-engineer-i | software engineer I | active | 3 | 11 | 4 | 11 | 0 | 0 | 0% | 100% | 36% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 3 | 15 | 3 | 13 | 2 | 0 | 7% | 20% | 20% |
| linkedin-graduate-devops | graduate devops engineer | active | 3 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 3 | 7 | 3 | 3 | 4 | 0 | 0% | 86% | 43% |
| linkedin-junior-security | junior security engineer | active | 3 | 8 | 3 | 6 | 2 | 0 | 0% | 88% | 38% |
| linkedin-junior-test | junior test engineer | low_priority | 3 | 14 | 3 | 8 | 6 | 0 | 29% | 71% | 21% |
| linkedin-junior-backend | junior backend developer | active | 3 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-associate-data | associate data engineer | low_priority | 3 | 12 | 2 | 11 | 1 | 0 | 8% | 58% | 17% |
| linkedin-junior-it-support | junior IT support | low_priority | 3 | 11 | 2 | 11 | 0 | 0 | 18% | 45% | 18% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 3 | 13 | 2 | 8 | 5 | 0 | 0% | 92% | 15% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 3 | 6 | 1 | 6 | 0 | 0 | 0% | 100% | 17% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 3 | 8 | 1 | 5 | 3 | 0 | 0% | 100% | 12% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 8 | 79 | 315 |
