# Metrics

All metrics are computed from `data/db.json`.

## Overall

| Metric | Value |
| --- | --- |
| Verified unique jobs | 24 |
| New jobs added through the pipeline | 24 |
| Strong open jobs (score >= threshold, tier <= 3, entry level) | 5 |
| Rejected false positives | 31 |
| Candidate attempts | 182 |
| Overall candidate valid rate | 47% |
| Seed roles loaded | 353 |
| Runs logged | 8 |
| Alerts raised | 8 |

## Ranking tiers

| Tier | Meaning | Jobs |
| --- | --- | --- |
| 1 | Fresh exact entry-level technology match | 5 |
| 2 | Fresh graduate or intern technology role | 0 |
| 3 | Fresh 0 to 1 year technical role | 0 |
| 4 | Strong technical role with unclear experience | 2 |
| 5 | Older but still-open relevant role | 17 |

## Sponsorship intelligence

| Category | Jobs |
| --- | --- |
| Sponsorship possible or unclear | 23 |
| No sponsorship | 1 |

## Work arrangement

| Arrangement | Jobs |
| --- | --- |
| Onsite | 14 |
| Hybrid | 9 |
| Remote | 1 |

## Jobs by location

| City or area | Jobs |
| --- | --- |
| Dublin | 20 |
| Cork | 2 |
| Remote | 1 |
| Limerick | 1 |

## Source scoreboard

| Source | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Sponsorship relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-guest | 148 | 57 | 110 | 27 | 11 | 9% | 85% | 100% | 39% |
| greenhouse | 23 | 18 | 11 | 4 | 8 | 91% | 70% | 87% | 78% |
| lever | 8 | 8 | 5 | 0 | 3 | 100% | 100% | 100% | 100% |
| ashby | 3 | 3 | 1 | 0 | 2 | 67% | 67% | 67% | 100% |

## Query scoreboard

| Query | Text | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | graduate software engineer | active | 2 | 11 | 5 | 0 | 6 | 5 | 27% | 100% | 45% |
| linkedin-software-intern | software engineer intern | active | 2 | 6 | 5 | 1 | 0 | 5 | 83% | 100% | 83% |
| exp-004-arm-a | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io... | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |
| linkedin-graduate-sysadmin | graduate systems administrator | active | 1 | 5 | 3 | 4 | 0 | 1 | 20% | 60% | 60% |
| linkedin-new-grad-software | new grad software engineer | active | 2 | 10 | 4 | 9 | 1 | 0 | 30% | 100% | 40% |
| linkedin-trainee-developer | trainee software developer | active | 1 | 5 | 3 | 5 | 0 | 0 | 20% | 100% | 60% |
| linkedin-graduate-programme | technology graduate programme | active | 1 | 5 | 3 | 4 | 1 | 0 | 20% | 80% | 60% |
| linkedin-junior-developer | junior developer | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-junior-software | junior software engineer | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-graduate-devops | graduate devops engineer | active | 1 | 4 | 2 | 4 | 0 | 0 | 0% | 100% | 50% |
| linkedin-junior-cloud | junior cloud engineer | active | 1 | 4 | 2 | 4 | 0 | 0 | 0% | 100% | 50% |
| linkedin-junior-security | junior security engineer | active | 1 | 3 | 2 | 2 | 1 | 0 | 0% | 67% | 67% |
| linkedin-graduate-qa | graduate qa engineer | active | 1 | 5 | 2 | 4 | 1 | 0 | 0% | 100% | 40% |
| linkedin-associate-software | associate software engineer | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-software-engineer-i | software engineer I | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-early-career | early career software engineer | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-university-graduate | university graduate software | active | 1 | 5 | 2 | 5 | 0 | 0 | 0% | 100% | 40% |
| linkedin-graduate-data-analyst | graduate data analyst | active | 1 | 5 | 1 | 1 | 4 | 0 | 0% | 20% | 20% |
| linkedin-graduate-data-engineer | graduate data engineer | active | 1 | 5 | 1 | 4 | 1 | 0 | 0% | 80% | 20% |
| linkedin-junior-data-analyst | junior data analyst | active | 1 | 5 | 1 | 4 | 1 | 0 | 0% | 20% | 20% |
| linkedin-graduate-cyber | graduate cybersecurity analyst | active | 1 | 1 | 1 | 1 | 0 | 0 | 0% | 100% | 100% |
| linkedin-junior-test | junior test engineer | active | 1 | 5 | 1 | 3 | 2 | 0 | 0% | 60% | 20% |
| linkedin-graduate-ai | graduate ai engineer | active | 1 | 5 | 1 | 3 | 2 | 0 | 0% | 100% | 20% |
| linkedin-junior-ml | junior machine learning engineer | active | 1 | 5 | 1 | 4 | 1 | 0 | 0% | 100% | 20% |
| linkedin-associate-data | associate data engineer | active | 1 | 3 | 1 | 3 | 0 | 0 | 0% | 67% | 33% |
| linkedin-graduate-fullstack | graduate full stack developer | active | 1 | 3 | 1 | 3 | 0 | 0 | 0% | 100% | 33% |
| linkedin-junior-backend | junior backend developer | active | 1 | 3 | 1 | 3 | 0 | 0 | 0% | 100% | 33% |
| linkedin-junior-frontend | junior frontend developer | active | 1 | 2 | 1 | 2 | 0 | 0 | 0% | 100% | 50% |
| linkedin-graduate-tech-support | graduate technical support | active | 1 | 5 | 1 | 3 | 2 | 0 | 0% | 40% | 20% |
| linkedin-graduate-embedded | graduate embedded software engineer | active | 1 | 2 | 1 | 2 | 0 | 0 | 0% | 100% | 50% |
| linkedin-associate-solutions | associate solutions engineer | active | 1 | 4 | 1 | 3 | 1 | 0 | 0% | 75% | 25% |
| linkedin-junior-it-support | junior IT support | active | 1 | 2 | 0 | 2 | 0 | 0 | 0% | 50% | 0% |
| linkedin-graduate-fintech | graduate fintech software | active | 1 | 5 | 0 | 2 | 3 | 0 | 0% | 80% | 0% |

## Daily trend

| Date | Runs | Candidates | New verified | Strong | False positives | Duplicates |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-24 | 8 | 182 | 24 | 5 | 31 | 124 |
