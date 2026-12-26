# Queries

Query registry for recurring sweeps. Search engine queries are small and targeted: one site, one location or level, and at most a small OR group. The default cycle searches 2 hours first, then 12, then 24.

Status: `active` = every cycle; `priority` = every cycle, high value; `low_priority` = every 24 hours; `retired` = kept for history only.

## LinkedIn guest

| ID | Adapter or engine | Query | Status | Runs | Found | Valid | Duplicates | False positives | New | Entry accuracy | Tech relevance | Precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| linkedin-graduate-software | linkedin-guest | graduate software engineer | active | 9 | 35 | 13 | 8 | 17 | 10 | 14% | 91% | 37% |
| linkedin-new-grad-software | linkedin-guest | new grad software engineer | active | 9 | 36 | 12 | 31 | 4 | 1 | 8% | 97% | 33% |
| linkedin-junior-developer | linkedin-guest | junior developer | low_priority | 8 | 28 | 10 | 28 | 0 | 0 | 7% | 89% | 36% |
| linkedin-junior-software | linkedin-guest | junior software engineer | low_priority | 8 | 29 | 10 | 29 | 0 | 0 | 3% | 93% | 34% |
| linkedin-software-intern | linkedin-guest | software engineer intern | priority | 9 | 19 | 11 | 10 | 2 | 7 | 89% | 68% | 58% |
| linkedin-graduate-data-analyst | linkedin-guest | graduate data analyst | active | 8 | 36 | 5 | 14 | 20 | 2 | 11% | 36% | 14% |
| linkedin-graduate-data-engineer | linkedin-guest | graduate data engineer | active | 8 | 35 | 8 | 29 | 4 | 2 | 14% | 77% | 23% |
| linkedin-junior-data-analyst | linkedin-guest | junior data analyst | low_priority | 8 | 38 | 5 | 32 | 6 | 0 | 21% | 32% | 13% |
| linkedin-graduate-devops | linkedin-guest | graduate devops engineer | low_priority | 8 | 26 | 11 | 25 | 1 | 0 | 8% | 96% | 42% |
| linkedin-junior-cloud | linkedin-guest | junior cloud engineer | active | 8 | 25 | 12 | 25 | 0 | 0 | 8% | 96% | 48% |
| linkedin-graduate-cyber | linkedin-guest | graduate cybersecurity analyst | active | 8 | 19 | 8 | 11 | 7 | 1 | 0% | 89% | 42% |
| linkedin-junior-security | linkedin-guest | junior security engineer | low_priority | 8 | 25 | 6 | 21 | 4 | 0 | 0% | 92% | 24% |
| linkedin-graduate-qa | linkedin-guest | graduate qa engineer | low_priority | 8 | 30 | 6 | 20 | 10 | 0 | 13% | 73% | 20% |
| linkedin-junior-test | linkedin-guest | junior test engineer | low_priority | 8 | 33 | 6 | 23 | 10 | 0 | 27% | 61% | 18% |
| linkedin-graduate-ai | linkedin-guest | graduate ai engineer | active | 8 | 30 | 10 | 26 | 3 | 1 | 20% | 87% | 33% |
| linkedin-junior-ml | linkedin-guest | junior machine learning engineer | low_priority | 8 | 27 | 8 | 25 | 2 | 0 | 22% | 89% | 30% |
| linkedin-associate-software | linkedin-guest | associate software engineer | low_priority | 8 | 29 | 9 | 29 | 0 | 0 | 3% | 97% | 31% |
| linkedin-associate-data | linkedin-guest | associate data engineer | low_priority | 8 | 30 | 4 | 29 | 1 | 0 | 7% | 67% | 13% |
| linkedin-software-engineer-i | linkedin-guest | software engineer I | low_priority | 8 | 30 | 9 | 30 | 0 | 0 | 3% | 97% | 30% |
| linkedin-graduate-fullstack | linkedin-guest | graduate full stack developer | low_priority | 8 | 19 | 3 | 19 | 0 | 0 | 0% | 100% | 16% |
| linkedin-junior-backend | linkedin-guest | junior backend developer | low_priority | 8 | 21 | 8 | 21 | 0 | 0 | 10% | 95% | 38% |
| linkedin-junior-frontend | linkedin-guest | junior frontend developer | low_priority | 8 | 14 | 1 | 11 | 3 | 0 | 0% | 100% | 7% |
| linkedin-graduate-tech-support | linkedin-guest | graduate technical support | active | 8 | 31 | 5 | 19 | 11 | 1 | 16% | 23% | 16% |
| linkedin-junior-it-support | linkedin-guest | junior IT support | low_priority | 8 | 27 | 8 | 24 | 1 | 2 | 15% | 48% | 30% |
| linkedin-graduate-sysadmin | linkedin-guest | graduate systems administrator | active | 8 | 37 | 17 | 36 | 0 | 1 | 19% | 65% | 46% |
| linkedin-graduate-embedded | linkedin-guest | graduate embedded software engineer | active | 8 | 18 | 5 | 14 | 3 | 1 | 6% | 94% | 28% |
| linkedin-graduate-fintech | linkedin-guest | graduate fintech software | low_priority | 8 | 33 | 6 | 23 | 10 | 0 | 3% | 94% | 18% |
| linkedin-associate-solutions | linkedin-guest | associate solutions engineer | active | 8 | 35 | 14 | 25 | 7 | 3 | 11% | 83% | 40% |
| linkedin-trainee-developer | linkedin-guest | trainee software developer | low_priority | 8 | 30 | 10 | 30 | 0 | 0 | 13% | 83% | 33% |
| linkedin-early-career | linkedin-guest | early career software engineer | low_priority | 8 | 32 | 11 | 32 | 0 | 0 | 6% | 91% | 34% |
| linkedin-university-graduate | linkedin-guest | university graduate software | low_priority | 8 | 32 | 11 | 32 | 0 | 0 | 6% | 88% | 34% |
| linkedin-graduate-programme | linkedin-guest | technology graduate programme | low_priority | 8 | 36 | 11 | 28 | 8 | 0 | 42% | 39% | 31% |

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
