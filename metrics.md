# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 37 |
| New jobs added through the pipeline | 37 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 9 |
| Rejected false positives | 102 |
| Candidate attempts | 740 |
| Overall candidate valid rate | 31% |
| Seed roles loaded | 353 |
| Runs logged | 16 |
| Alerts raised | 12 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 8 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 11 |
| 5 | Older but still-open relevant role | 17 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 34 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 20 |
| Hybrid | 14 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 29 |
| Cork | 5 |
| Remote | 1 |
| Limerick | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 629 | 143 | 507 | 98 | 24 | 11% | 77% | 96% | 23% |
| greenhouse | 79 | 58 | 67 | 4 | 8 | 87% | 61% | 86% | 73% |
| lever | 20 | 20 | 17 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 11 | 11 | 9 | 0 | 2 | 55% | 55% | 55% | 100% |
| workday | 1 | 0 | 0 | 1 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 6 | 26 | 8 | 5 | 14 | 7 | 15% | 92% | 31% |
| linkedin-software-intern | software engineer intern | priority | 6 | 12 | 8 | 4 | 1 | 7 | 83% | 83% | 67% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 5 | 24 | 7 | 16 | 6 | 2 | 12% | 79% | 29% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 5 | 25 | 3 | 8 | 15 | 2 | 8% | 24% | 12% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 5 | 25 | 9 | 24 | 0 | 1 | 16% | 60% | 36% |
| linkedin-new-grad-software | new grad software engineer | active | 6 | 27 | 8 | 23 | 3 | 1 | 11% | 100% | 30% |
| linkedin-graduate-ai | graduate ai engineer | active | 5 | 21 | 5 | 17 | 3 | 1 | 24% | 86% | 24% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 5 | 25 | 4 | 20 | 4 | 1 | 12% | 72% | 16% |
| linkedin-graduate-tech-support | graduate technical support | active | 5 | 23 | 4 | 14 | 8 | 1 | 9% | 26% | 17% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 5 | 12 | 2 | 9 | 2 | 1 | 0% | 100% | 17% |
| linkedin-early-career | early career software engineer | low_priority | 5 | 22 | 6 | 22 | 0 | 0 | 0% | 95% | 27% |
| linkedin-university-graduate | university graduate software | low_priority | 5 | 22 | 6 | 22 | 0 | 0 | 0% | 91% | 27% |
| linkedin-junior-developer | junior developer | low_priority | 5 | 19 | 5 | 19 | 0 | 0 | 5% | 89% | 26% |
| linkedin-junior-software | junior software engineer | low_priority | 5 | 20 | 5 | 20 | 0 | 0 | 0% | 95% | 25% |
| linkedin-junior-cloud | junior cloud engineer | active | 5 | 16 | 5 | 16 | 0 | 0 | 6% | 94% | 31% |
| linkedin-associate-software | associate software engineer | low_priority | 5 | 20 | 5 | 20 | 0 | 0 | 0% | 100% | 25% |
| linkedin-software-engineer-i | software engineer I | low_priority | 5 | 21 | 5 | 21 | 0 | 0 | 0% | 100% | 24% |
| linkedin-trainee-developer | trainee software developer | low_priority | 5 | 21 | 5 | 21 | 0 | 0 | 10% | 86% | 24% |
| linkedin-graduate-programme | technology graduate programme | low_priority | 5 | 21 | 5 | 16 | 5 | 0 | 24% | 33% | 24% |
| linkedin-graduate-devops | graduate devops engineer | low_priority | 5 | 15 | 4 | 15 | 0 | 0 | 7% | 93% | 27% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 5 | 12 | 4 | 6 | 6 | 0 | 0% | 83% | 33% |
| linkedin-junior-security | junior security engineer | low_priority | 5 | 17 | 4 | 14 | 3 | 0 | 0% | 88% | 24% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 5 | 22 | 4 | 16 | 6 | 0 | 14% | 77% | 18% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 5 | 15 | 4 | 13 | 2 | 0 | 27% | 87% | 27% |
| linkedin-junior-backend | junior backend developer | low_priority | 5 | 15 | 4 | 15 | 0 | 0 | 7% | 93% | 27% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 5 | 25 | 3 | 22 | 3 | 0 | 12% | 24% | 12% |
| linkedin-junior-test | junior test engineer | low_priority | 5 | 21 | 3 | 15 | 6 | 0 | 24% | 76% | 14% |
| linkedin-associate-data | associate data engineer | low_priority | 5 | 21 | 2 | 20 | 1 | 0 | 10% | 57% | 10% |
| linkedin-junior-it-support | junior IT support | low_priority | 5 | 16 | 2 | 16 | 0 | 0 | 19% | 31% | 12% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 5 | 22 | 2 | 15 | 7 | 0 | 0% | 95% | 9% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 5 | 15 | 1 | 15 | 0 | 0 | 0% | 100% | 7% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 5 | 11 | 1 | 8 | 3 | 0 | 0% | 100% | 9% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 8 | 79 | 315 |
| 2026-12-25 | 4 | 302 | 2 | 1 | 24 | 270 |
