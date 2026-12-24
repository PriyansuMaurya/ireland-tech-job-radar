# Queries

Query registry for recurring sweeps. Search engine queries are small and targeted: one site, one location or level, and at most a small OR group. The default cycle searches 2 hours first, then 12, then 24.

Status: `active` = every cycle; `priority` = every cycle, high value; `low_priority` = every 24 hours; `retired` = kept for history only.

## LinkedIn guest

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | linkedin-guest | graduate software engineer | active | 4 | 16 | 7 | 0 | 9 | 7 | 19% | 100% | 44% |
| linkedin-new-grad-software | linkedin-guest | new grad software engineer | active | 4 | 17 | 7 | 14 | 2 | 1 | 18% | 100% | 41% |
| linkedin-junior-developer | linkedin-guest | junior developer | active | 3 | 9 | 4 | 9 | 0 | 0 | 0% | 100% | 44% |
| linkedin-junior-software | linkedin-guest | junior software engineer | active | 3 | 10 | 4 | 10 | 0 | 0 | 0% | 100% | 40% |
| linkedin-software-intern | linkedin-guest | software engineer intern | priority | 4 | 10 | 7 | 3 | 1 | 6 | 80% | 90% | 70% |
| linkedin-graduate-data-analyst | linkedin-guest | graduate data analyst | active | 3 | 15 | 3 | 2 | 11 | 2 | 7% | 20% | 20% |
| linkedin-graduate-data-engineer | linkedin-guest | graduate data engineer | active | 3 | 15 | 4 | 11 | 3 | 1 | 13% | 73% | 27% |
| linkedin-junior-data-analyst | linkedin-guest | junior data analyst | low_priority | 3 | 15 | 3 | 13 | 2 | 0 | 7% | 20% | 20% |
| linkedin-graduate-devops | linkedin-guest | graduate devops engineer | active | 3 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-junior-cloud | linkedin-guest | junior cloud engineer | active | 3 | 9 | 4 | 9 | 0 | 0 | 0% | 100% | 44% |
| linkedin-graduate-cyber | linkedin-guest | graduate cybersecurity analyst | active | 3 | 7 | 3 | 3 | 4 | 0 | 0% | 86% | 43% |
| linkedin-junior-security | linkedin-guest | junior security engineer | active | 3 | 8 | 3 | 6 | 2 | 0 | 0% | 88% | 38% |
| linkedin-graduate-qa | linkedin-guest | graduate qa engineer | low_priority | 3 | 14 | 4 | 8 | 6 | 0 | 21% | 79% | 29% |
| linkedin-junior-test | linkedin-guest | junior test engineer | low_priority | 3 | 14 | 3 | 8 | 6 | 0 | 29% | 71% | 21% |
| linkedin-graduate-ai | linkedin-guest | graduate ai engineer | active | 3 | 12 | 5 | 9 | 2 | 1 | 33% | 83% | 42% |
| linkedin-junior-ml | linkedin-guest | junior machine learning engineer | active | 3 | 11 | 4 | 9 | 2 | 0 | 27% | 91% | 36% |
| linkedin-associate-software | linkedin-guest | associate software engineer | active | 3 | 10 | 4 | 10 | 0 | 0 | 0% | 100% | 40% |
| linkedin-associate-data | linkedin-guest | associate data engineer | low_priority | 3 | 12 | 2 | 11 | 1 | 0 | 8% | 58% | 17% |
| linkedin-software-engineer-i | linkedin-guest | software engineer I | active | 3 | 11 | 4 | 11 | 0 | 0 | 0% | 100% | 36% |
| linkedin-graduate-fullstack | linkedin-guest | graduate full stack developer | low_priority | 3 | 6 | 1 | 6 | 0 | 0 | 0% | 100% | 17% |
| linkedin-junior-backend | linkedin-guest | junior backend developer | active | 3 | 8 | 3 | 8 | 0 | 0 | 0% | 100% | 38% |
| linkedin-junior-frontend | linkedin-guest | junior frontend developer | low_priority | 3 | 8 | 1 | 5 | 3 | 0 | 0% | 100% | 12% |
| linkedin-graduate-tech-support | linkedin-guest | graduate technical support | active | 3 | 13 | 4 | 6 | 6 | 1 | 8% | 38% | 31% |
| linkedin-junior-it-support | linkedin-guest | junior IT support | low_priority | 3 | 11 | 2 | 11 | 0 | 0 | 18% | 45% | 18% |
| linkedin-graduate-sysadmin | linkedin-guest | graduate systems administrator | active | 3 | 15 | 8 | 14 | 0 | 1 | 20% | 73% | 53% |
| linkedin-graduate-embedded | linkedin-guest | graduate embedded software engineer | active | 3 | 8 | 2 | 5 | 2 | 1 | 0% | 100% | 25% |
| linkedin-graduate-fintech | linkedin-guest | graduate fintech software | low_priority | 3 | 13 | 2 | 8 | 5 | 0 | 0% | 92% | 15% |
| linkedin-associate-solutions | linkedin-guest | associate solutions engineer | active | 3 | 14 | 5 | 9 | 4 | 1 | 14% | 86% | 36% |
| linkedin-trainee-developer | linkedin-guest | trainee software developer | active | 3 | 11 | 5 | 11 | 0 | 0 | 9% | 91% | 45% |
| linkedin-early-career | linkedin-guest | early career software engineer | active | 3 | 12 | 5 | 12 | 0 | 0 | 0% | 100% | 42% |
| linkedin-university-graduate | linkedin-guest | university graduate software | active | 3 | 12 | 5 | 12 | 0 | 0 | 0% | 92% | 42% |
| linkedin-graduate-programme | linkedin-guest | technology graduate programme | active | 3 | 11 | 5 | 8 | 3 | 0 | 18% | 55% | 45% |

## Reddit discovery

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reddit-develeire-hiring-grad | reddit | site:reddit.com/r/DevelEire "hiring" "graduate" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-develeire-internship | reddit | site:reddit.com/r/DevelEire "internship" 2027 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-develeire-grad-application | reddit | site:reddit.com/r/DevelEire "graduate" "application" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-ireland-software-jobs | reddit | site:reddit.com/r/ireland "jobs" "software" "graduate" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-cseu-dublin-grad | reddit | site:reddit.com/r/cscareerquestionsEU "Dublin" "graduate" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-referral-grad-software | reddit | site:reddit.com "Ireland" "graduate software" "referral" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-junior-hiring-dublin | reddit | site:reddit.com "Dublin" "hiring" "junior developer" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| reddit-reopened-graduate | reddit | site:reddit.com "Ireland" "reopened" "graduate" "application" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Ashby

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-ashby-graduate-dublin | google | site:jobs.ashbyhq.com "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-ashby-graduate-ireland | google | site:jobs.ashbyhq.com "graduate" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-ashby-intern-dublin | google | site:jobs.ashbyhq.com "intern" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-ashby-junior-remote | google | site:jobs.ashbyhq.com "junior" "remote Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-ashby-early-career | google | site:jobs.ashbyhq.com "early career" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Career pages

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-careers-grad-software-dublin | google | "graduate software engineer" "Dublin" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-junior-developer-cork | google | "junior developer" "Cork" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-grad-data-galway | google | "graduate data analyst" "Galway" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-intern-ireland | google | "software engineer intern" "Ireland" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-tech-graduate-programme | google | "technology graduate programme" "Dublin" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-early-career | google | "early career" "software engineer" "Ireland" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-careers-associate-ireland | google | "associate software engineer" "Ireland" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Fresh dated

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-fresh-gh-after | google | site:job-boards.greenhouse.io "graduate" "Dublin" after:2026-12-20 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-fresh-lever-after | google | site:jobs.lever.co "associate" "Dublin" after:2026-12-20 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-fresh-ashby-after | google | site:jobs.ashbyhq.com "graduate" "Ireland" after:2026-12-20 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-fresh-careers-window | google | "graduate software engineer" "Ireland" after:2026-12-01 before:2026-12-31 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-fresh-junior-window | google | "junior software developer" "Dublin" after:2026-12-01 before:2026-12-31 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-fresh-workday-window | google | site:myworkdayjobs.com "graduate" "Ireland" after:2026-12-01 before:2026-12-31 | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Greenhouse

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-gh-graduate-dublin | google | site:job-boards.greenhouse.io "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-intern-dublin | google | site:job-boards.greenhouse.io "intern" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-junior-cork | google | site:job-boards.greenhouse.io "junior" "Cork" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-newgrad-galway | google | site:job-boards.greenhouse.io "new grad" "Galway" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-associate-ireland | google | site:job-boards.greenhouse.io "associate software engineer" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-entry-ireland | google | site:job-boards.greenhouse.io "software engineer" "entry level" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-old-domain-graduate | google | site:boards.greenhouse.io "graduate software" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-gh-graduate-data | google | site:job-boards.greenhouse.io "graduate data" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Lever

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-lever-graduate-dublin | google | site:jobs.lever.co "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-lever-associate-dublin | google | site:jobs.lever.co "associate" "Dublin" "engineer" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-lever-intern-ireland | google | site:jobs.lever.co "intern" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-lever-junior-cork | google | site:jobs.lever.co "junior" "Cork" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-lever-graduate-galway | google | site:jobs.lever.co "graduate" "Galway" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-lever-data-analyst | google | site:jobs.lever.co "junior data" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Non-Dublin

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-place-cork-grad | google | "graduate software engineer" "Cork" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-galway-grad | google | "graduate software engineer" "Galway" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-limerick-junior | google | "junior developer" "Limerick" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-waterford-grad | google | "graduate developer" "Waterford" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-athlone-junior | google | "junior software engineer" "Athlone" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-sligo-grad | google | "graduate engineer" "Sligo" "software" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-kilkenny-grad | google | "graduate software" "Kilkenny" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-kerry-junior | google | "junior developer" "Kerry" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-donegal-grad | google | "graduate developer" "Donegal" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-ireland-entry | google | "entry level developer" "Ireland" -site:linkedin.com | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-place-remote-ireland | google | "graduate software engineer" "remote" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - SmartRecruiters

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-sr-graduate-dublin | google | site:jobs.smartrecruiters.com "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sr-intern-ireland | google | site:jobs.smartrecruiters.com "intern" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sr-junior-developer | google | site:jobs.smartrecruiters.com "junior developer" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sr-associate-data | google | site:jobs.smartrecruiters.com "associate data" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Sponsorship signals

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-sponsor-software-dublin | google | "software engineer" "visa sponsorship" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sponsor-graduate-permit | google | "graduate" "employment permit" "Ireland" "engineer" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sponsor-critical-skills | google | "critical skills employment permit" "software engineer" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-sponsor-stamp1g | google | "stamp 1G" "software engineer" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Search engine - Workday

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-workday-graduate-software | google | site:myworkdayjobs.com "graduate software" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workday-intern-dublin | google | site:myworkdayjobs.com "intern" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workday-junior-ireland | google | site:myworkdayjobs.com "junior" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workday-new-graduate | google | site:myworkdayjobs.com "new graduate" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workday-associate-engineer | google | site:myworkdayjobs.com "associate engineer" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## Technical communities

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-github-hiring-dublin | google | site:github.com "we are hiring" "Dublin" "engineer" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-hn-hiring-dublin | google | site:news.ycombinator.com "hiring" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-hn-ireland-intern | google | site:news.ycombinator.com "Ireland" "intern" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-yc-dublin | google | site:ycombinator.com/companies "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-hn-whoishiring-dublin | google | "Who is hiring" "Dublin" "software" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workable-graduate-ireland | google | site:apply.workable.com "graduate" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-workable-graduate-dublin | google | site:jobs.workable.com "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-teamtailor-graduate-ireland | google | site:teamtailor.com "graduate software" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-recruitee-graduate-dublin | google | site:recruitee.com "graduate" "Dublin" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-personio-graduate-ireland | google | site:*.personio.de "graduate" "Ireland" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## University and public sector

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| google-university-galway-research | google | site:universityofgalway.ie "research assistant" "software" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-university-galway-tech | google | "University of Galway" "research assistant" "software" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-trinity-tech | google | site:tcd.ie careers "software" "research" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-ucd-tech | google | site:ucd.ie careers "software" "research" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-publicjobs-software | google | site:publicjobs.ie "software" "graduate" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-publicjobs-developer | google | site:publicjobs.ie "developer" | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
| google-research-centres | google | "Tyndall" OR "Lero" OR "CeADAR" "research" "software" Ireland | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## exp-004 arm A: top ATS bundle

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-004-arm-a | google | (site:job-boards.greenhouse.io OR site:boards.greenhouse.io OR site:jobs.lever.co OR site:jobs.ashbyhq.com OR site:jobs.smartrecruiters.com OR site:apply.workable.com) Ireland (graduate OR junior OR intern OR "entry level") (software OR developer OR engineer) | active | 0 | 4 | 4 | 0 | 0 | 4 | 100% | 100% | 100% |

## exp-004 arm B: broad Dublin query

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-004-arm-b-dublin | google | Dublin (graduate OR junior OR "entry level" OR intern) (software OR developer OR engineer OR data OR cloud) job | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |

## exp-004 arm B: broad regional query

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exp-004-arm-b-regions | google | (Galway OR Cork OR Limerick OR Waterford) (graduate OR junior OR "entry level" OR intern) (software OR developer OR engineer OR data OR cloud) job | active | 0 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a |
