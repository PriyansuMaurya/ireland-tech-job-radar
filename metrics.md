# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 36 |
| New jobs added through the pipeline | 36 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 8 |
| Rejected false positives | 83 |
| Candidate attempts | 600 |
| Overall candidate valid rate | 36% |
| Seed roles loaded | 353 |
| Runs logged | 14 |
| Alerts raised | 11 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 7 |
| 2 | Fresh graduate or intern technology role | 1 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 11 |
| 5 | Older but still-open relevant role | 17 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 33 |
| Requires existing work authorisation | 2 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 19 |
| Hybrid | 14 |
| Remote | 3 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 28 |
| Cork | 5 |
| Remote | 1 |
| Limerick | 1 |
| Galway | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 508 | 142 | 406 | 79 | 23 | 13% | 77% | 95% | 28% |
| greenhouse | 65 | 48 | 53 | 4 | 8 | 88% | 62% | 86% | 74% |
| lever | 17 | 17 | 14 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 9 | 9 | 7 | 0 | 2 | 56% | 56% | 56% | 100% |
| workday | 1 | 0 | 0 | 1 | 0 | 0% | 0% | 0% | 0% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 5 | 21 | 8 | 5 | 9 | 7 | 19% | 95% | 38% |
| linkedin-software-intern | software engineer intern | priority | 5 | 11 | 7 | 4 | 1 | 6 | 82% | 82% | 64% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-associate-solutions | associate solutions engineer | active | 4 | 19 | 7 | 13 | 4 | 2 | 16% | 84% | 37% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 4 | 20 | 3 | 6 | 12 | 2 | 10% | 15% | 15% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 4 | 20 | 9 | 19 | 0 | 1 | 20% | 65% | 45% |
| linkedin-new-grad-software | new grad software engineer | active | 5 | 22 | 8 | 19 | 2 | 1 | 14% | 100% | 36% |
| linkedin-graduate-ai | graduate ai engineer | active | 4 | 17 | 5 | 13 | 3 | 1 | 29% | 82% | 29% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 4 | 20 | 4 | 16 | 3 | 1 | 15% | 70% | 20% |
| linkedin-graduate-tech-support | graduate technical support | active | 4 | 18 | 4 | 11 | 6 | 1 | 11% | 28% | 22% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 4 | 10 | 2 | 7 | 2 | 1 | 0% | 100% | 20% |
| linkedin-early-career | early career software engineer | active | 4 | 17 | 6 | 17 | 0 | 0 | 0% | 100% | 35% |
| linkedin-university-graduate | university graduate software | active | 4 | 17 | 6 | 17 | 0 | 0 | 0% | 94% | 35% |
| linkedin-junior-developer | junior developer | active | 4 | 14 | 5 | 14 | 0 | 0 | 7% | 93% | 36% |
| linkedin-junior-software | junior software engineer | active | 4 | 15 | 5 | 15 | 0 | 0 | 0% | 100% | 33% |
| linkedin-junior-cloud | junior cloud engineer | active | 4 | 14 | 5 | 14 | 0 | 0 | 7% | 93% | 36% |
| linkedin-associate-software | associate software engineer | active | 4 | 15 | 5 | 15 | 0 | 0 | 0% | 100% | 33% |
| linkedin-software-engineer-i | software engineer I | active | 4 | 16 | 5 | 16 | 0 | 0 | 0% | 100% | 31% |
| linkedin-trainee-developer | trainee software developer | active | 4 | 16 | 5 | 16 | 0 | 0 | 12% | 88% | 31% |
| linkedin-graduate-programme | technology graduate programme | active | 4 | 16 | 5 | 13 | 3 | 0 | 25% | 38% | 31% |
| linkedin-graduate-devops | graduate devops engineer | active | 4 | 13 | 4 | 13 | 0 | 0 | 8% | 92% | 31% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 4 | 9 | 4 | 4 | 5 | 0 | 0% | 78% | 44% |
| linkedin-junior-security | junior security engineer | active | 4 | 13 | 4 | 11 | 2 | 0 | 0% | 85% | 31% |
| linkedin-graduate-qa | graduate qa engineer | low_priority | 4 | 19 | 4 | 13 | 6 | 0 | 16% | 79% | 21% |
| linkedin-junior-ml | junior machine learning engineer | low_priority | 4 | 14 | 4 | 12 | 2 | 0 | 29% | 86% | 29% |
| linkedin-junior-backend | junior backend developer | active | 4 | 13 | 4 | 13 | 0 | 0 | 8% | 92% | 31% |
| linkedin-junior-data-analyst | junior data analyst | low_priority | 4 | 20 | 3 | 17 | 3 | 0 | 15% | 15% | 15% |
| linkedin-junior-test | junior test engineer | low_priority | 4 | 19 | 3 | 13 | 6 | 0 | 26% | 74% | 16% |
| linkedin-associate-data | associate data engineer | low_priority | 4 | 17 | 2 | 16 | 1 | 0 | 12% | 53% | 12% |
| linkedin-junior-it-support | junior IT support | low_priority | 4 | 14 | 2 | 14 | 0 | 0 | 21% | 36% | 14% |
| linkedin-graduate-fintech | graduate fintech software | low_priority | 4 | 18 | 2 | 12 | 6 | 0 | 0% | 94% | 11% |
| linkedin-graduate-fullstack | graduate full stack developer | low_priority | 4 | 11 | 1 | 11 | 0 | 0 | 0% | 100% | 9% |
| linkedin-junior-frontend | junior frontend developer | low_priority | 4 | 10 | 1 | 7 | 3 | 0 | 0% | 100% | 10% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 12 | 438 | 35 | 8 | 79 | 315 |
| 2026-12-25 | 2 | 162 | 1 | 0 | 5 | 153 |
