# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 29 |
| New jobs added through the pipeline | 29 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 6 |
| Rejected false positives | 48 |
| Candidate attempts | 315 |
| Overall candidate valid rate | 42% |
| Seed roles loaded | 353 |
| Runs logged | 10 |
| Alerts raised | 9 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 6 |
| 2 | Fresh graduate or intern technology role | 0 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 6 |
| 5 | Older but still-open relevant role | 17 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 27 |
| No sponsorship | 1 |
| Requires existing work authorisation | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 17 |
| Hybrid | 11 |
| Remote | 1 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 23 |
| Cork | 4 |
| Remote | 1 |
| Limerick | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 262 | 88 | 202 | 44 | 16 | 8% | 79% | 98% | 34% |
| greenhouse | 37 | 28 | 25 | 4 | 8 | 89% | 65% | 86% | 76% |
| lever | 11 | 11 | 8 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 5 | 5 | 3 | 0 | 2 | 60% | 60% | 60% | 100% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 3 | 14 | 6 | 0 | 8 | 6 | 21% | 100% | 43% |
| linkedin-software-intern | software engineer intern | priority | 3 | 8 | 6 | 2 | 0 | 6 | 75% | 100% | 75% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-new-grad-software | new grad software engineer | active | 3 | 15 | 6 | 12 | 2 | 1 | 20% | 100% | 40% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 2 | 10 | 5 | 9 | 0 | 1 | 10% | 60% | 50% |
| linkedin-associate-solutions | associate solutions engineer | active | 2 | 9 | 3 | 6 | 2 | 1 | 11% | 78% | 33% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 2 | 10 | 2 | 1 | 8 | 1 | 0% | 20% | 20% |
| linkedin-junior-cloud | junior cloud engineer | active | 2 | 8 | 4 | 8 | 0 | 0 | 0% | 100% | 50% |
| linkedin-trainee-developer | trainee software developer | active | 2 | 9 | 4 | 9 | 0 | 0 | 11% | 89% | 44% |
| linkedin-early-career | early career software engineer | active | 2 | 10 | 4 | 10 | 0 | 0 | 0% | 100% | 40% |
| linkedin-university-graduate | university graduate software | active | 2 | 10 | 4 | 10 | 0 | 0 | 0% | 90% | 40% |
| linkedin-graduate-programme | technology graduate programme | active | 2 | 10 | 4 | 7 | 3 | 0 | 20% | 50% | 40% |
| linkedin-junior-developer | junior developer | active | 2 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-junior-software | junior software engineer | active | 2 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-graduate-devops | graduate devops engineer | active | 2 | 7 | 3 | 7 | 0 | 0 | 0% | 100% | 43% |
| linkedin-junior-security | junior security engineer | active | 2 | 6 | 3 | 5 | 1 | 0 | 0% | 83% | 50% |
| linkedin-associate-software | associate software engineer | active | 2 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-software-engineer-i | software engineer I | active | 2 | 9 | 3 | 9 | 0 | 0 | 0% | 100% | 33% |
| linkedin-graduate-tech-support | graduate technical support | active | 2 | 10 | 3 | 6 | 4 | 0 | 10% | 40% | 30% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 2 | 10 | 2 | 9 | 1 | 0 | 0% | 60% | 20% |
| linkedin-junior-data-analyst | junior data analyst | active | 2 | 10 | 2 | 9 | 1 | 0 | 0% | 20% | 20% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 2 | 2 | 2 | 2 | 0 | 0 | 0% | 100% | 100% |
| linkedin-graduate-qa | graduate qa engineer | active | 2 | 9 | 2 | 6 | 3 | 0 | 0% | 89% | 22% |
| linkedin-junior-backend | junior backend developer | active | 2 | 6 | 2 | 6 | 0 | 0 | 0% | 100% | 33% |
| linkedin-junior-test | junior test engineer | active | 2 | 9 | 1 | 5 | 4 | 0 | 22% | 56% | 11% |
| linkedin-graduate-ai | graduate ai engineer | active | 2 | 7 | 1 | 5 | 2 | 0 | 0% | 86% | 14% |
| linkedin-junior-ml | junior machine learning engineer | active | 2 | 6 | 1 | 5 | 1 | 0 | 0% | 100% | 17% |
| linkedin-associate-data | associate data engineer | active | 2 | 7 | 1 | 7 | 0 | 0 | 0% | 43% | 14% |
| linkedin-graduate-fullstack | graduate full stack developer | active | 2 | 5 | 1 | 5 | 0 | 0 | 0% | 100% | 20% |
| linkedin-junior-frontend | junior frontend developer | active | 2 | 3 | 1 | 3 | 0 | 0 | 0% | 100% | 33% |
| linkedin-junior-it-support | junior IT support | active | 2 | 6 | 1 | 6 | 0 | 0 | 17% | 33% | 17% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 2 | 3 | 1 | 3 | 0 | 0 | 0% | 100% | 33% |
| linkedin-graduate-fintech | graduate fintech software | active | 2 | 10 | 1 | 6 | 4 | 0 | 0% | 90% | 10% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 10 | 315 | 29 | 6 | 48 | 232 |
