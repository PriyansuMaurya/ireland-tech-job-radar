# Sources

Living registry of job platforms, ATS platforms, search engines, communities and employer career pages. Performance comes from `data/db.json`.

Access legend: `api` = public JSON endpoint used by the pipeline; `html` = public HTML page; `submit` = discovery happens in a manual sweep and candidates are submitted to the pipeline; `blocked` = automated access blocked during the pilot; `manual` = human review only.

## ATS platforms

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Greenhouse | api | greenhouse | high | yes | https://boards-api.greenhouse.io/v1/boards/{token}/jobs | 135 | 8 | 73% | Public board and job API with full descriptions and posting dates. |
| Workday | api | workday | high | yes | https://myworkdayjobs.com | 3 | 0 | 0% | Public CXS list and job detail API on each tenant; can return HTTP 429. |
| Lever | api | lever | high | yes | https://api.lever.co/v0/postings/{token}?mode=json | 32 | 3 | 100% | Public postings API with full descriptions and creation times. |
| SmartRecruiters | api | smartrecruiters | high | yes | https://api.smartrecruiters.com/v1/companies/{company}/postings | 0 | 0 | n/a | Public postings API. |
| Ashby | api | ashby | high | yes | https://api.ashbyhq.com/posting-api/job-board/{token} | 19 | 2 | 100% | Public job board API. |
| Teamtailor | submit | - | normal | yes | https://*.teamtailor.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Workable | submit | - | normal | yes | https://apply.workable.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Personio | submit | - | normal | yes | https://*.personio.de | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| iCIMS | submit | - | normal | yes | https://*.icims.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| SAP SuccessFactors | submit | - | normal | yes | https://*.successfactors.eu | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Oracle Recruiting | submit | - | normal | yes | https://*.oraclecloud.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Recruitee / Tellent | submit | - | normal | yes | https://*.recruitee.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| BambooHR | submit | - | normal | yes | https://*.bamboohr.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Jobvite | submit | - | normal | yes | https://jobs.jobvite.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Pinpoint | submit | - | normal | yes | https://*.pinpointhq.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Breezy HR | submit | - | normal | yes | https://*.breezy.hr | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Rippling | submit | - | normal | yes | https://*.rippling.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Eightfold AI | submit | - | normal | yes | https://*.eightfold.ai | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| UKG | submit | - | normal | yes | https://*.ukg.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Dayforce | submit | - | normal | yes | https://*.dayforcehcm.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Oracle Taleo | submit | - | normal | yes | https://*.taleo.net | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| JazzHR | submit | - | normal | yes | https://*.applytojob.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Zoho Recruit | submit | - | normal | yes | https://*.zohorecruit.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| ADP Workforce Now | submit | - | normal | yes | https://workforcenow.adp.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Bullhorn | submit | - | normal | yes | https://*.bullhornstaffing.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| ApplicantStack | submit | - | normal | yes | https://*.applicantstack.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| ApplicantPro | submit | - | normal | yes | https://*.applicantpro.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Comeet | submit | - | normal | yes | https://*.comeet.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| JobAdder | submit | - | normal | yes | https://*.jobadder.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| JobScore | submit | - | normal | yes | https://*.jobscore.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Jobsoid | submit | - | normal | yes | https://*.jobsoid.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Manatal | submit | - | normal | yes | https://*.manatal.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Fountain | submit | - | normal | yes | https://*.fountain.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Freshteam | submit | - | normal | yes | https://*.freshteam.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Cornerstone / TalentLink | submit | - | normal | yes | https://*.cornerstoneondemand.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Eploy | submit | - | normal | yes | https://*.eploy.co.uk | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Recruiterflow | submit | - | normal | yes | https://*.recruiterflow.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Recruitive | submit | - | normal | yes | https://*.recruiti.co.uk | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| TalentLyft | submit | - | normal | yes | https://*.talentlyft.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| TalentReef | submit | - | normal | yes | https://*.talentreef.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Softgarden | submit | - | normal | yes | https://*.softgarden.io | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| JOIN | submit | - | normal | yes | https://join.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Gem | submit | - | normal | yes | https://*.gem.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| CATS | submit | - | normal | yes | https://*.catsone.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| ClayHR | submit | - | normal | yes | https://*.clayhr.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Clockwork | submit | - | normal | yes | https://*.clockwork.email | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Harbour ATS | submit | - | normal | yes | https://*.harbourats.com | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |
| Homerun | submit | - | normal | yes | https://*.homerun.co | 0 | 0 | n/a | Manual discovery. Submit the original posting URL. |

## Employer career pages

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Employer career pages | submit | - | high | yes | companies.md | 0 | 0 | n/a | Large tech, multinationals, SaaS, fintech, cyber, cloud, AI, data, semiconductors, telecoms, consultancies, Irish startups, foreign firms with Irish offices, banks and insurers, health tech, aviation tech, e-commerce and gaming. See companies.md. |

## Job platforms

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LinkedIn Jobs | html | linkedin-guest | high | yes | https://ie.linkedin.com/jobs | 1060 | 34 | 28% | Guest job search API and public job pages. Default sweep source. Use low volume. |
| Indeed Ireland | submit | - | high | yes | https://ie.indeed.com | 0 | 0 | n/a | Discovery in manual sweeps. Submit the original employer or ATS URL. |
| IrishJobs.ie | blocked | - | high | yes | https://www.irishjobs.ie | 0 | 0 | n/a | HTTP 403 to automated requests in the pilot. Manual sweep and submit the original URL. |
| Jobs.ie | blocked | - | normal | yes | https://www.jobs.ie | 0 | 0 | n/a | Returned a JavaScript shell in the pilot. Manual sweep and submit the original URL. |
| Glassdoor Ireland | submit | - | normal | yes | https://www.glassdoor.ie | 0 | 0 | n/a | Discovery only. Use the employer or ATS URL for verification. |
| JobsIreland | submit | - | normal | yes | https://www.jobsireland.ie | 0 | 0 | n/a | Public employment service job board. Discovery only. |
| GradIreland | submit | - | high | yes | https://gradireland.com | 0 | 0 | n/a | Graduate job and internship board. Discovery only. |
| Prospects | submit | - | normal | yes | https://www.prospects.ac.uk | 0 | 0 | n/a | Graduate careers site. Check Ireland-located roles only. |
| Jobbio | submit | - | normal | yes | https://jobbio.com | 0 | 0 | n/a | Discovery only. |
| IrishTalents | submit | - | normal | yes | https://www.irishtalents.com | 0 | 0 | n/a | Discovery only. |
| GetGot | submit | - | normal | yes | https://getgot.io | 0 | 0 | n/a | Discovery only. |
| Talent.com | submit | - | normal | yes | https://ie.talent.com | 0 | 0 | n/a | Aggregator. Find the original posting. |
| Jooble | submit | - | normal | yes | https://ie.jooble.org | 0 | 0 | n/a | Aggregator. Find the original posting. |
| Adzuna Ireland | submit | - | normal | yes | https://www.adzuna.ie | 0 | 0 | n/a | Aggregator with an API that needs a key. Manual sweep until a key is set. |
| Google Jobs | submit | - | normal | yes | https://www.google.com/search?ibp=htl;jobs&q=graduate+software+engineer+Ireland | 0 | 0 | n/a | Discovery only. Query groups are in queries.json. |

## Reddit (discovery only)

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r/DevelEire | submit | - | high | yes | https://www.reddit.com/r/DevelEire/ | 0 | 0 | n/a | Irish developer community. Look for hiring threads, referrals, internships and reopened graduate applications. |
| r/ireland | submit | - | normal | yes | https://www.reddit.com/r/ireland/ | 0 | 0 | n/a | General Irish community. Hiring posts and company mentions. |
| r/cscareerquestionsEU | submit | - | normal | yes | https://www.reddit.com/r/cscareerquestionsEU/ | 0 | 0 | n/a | European tech careers. Filter for Ireland. |
| r/ITCareerQuestions | submit | - | normal | yes | https://www.reddit.com/r/ITCareerQuestions/ | 0 | 0 | n/a | IT and support careers. Filter for Ireland. |
| Reddit Search | submit | - | normal | yes | https://www.reddit.com/search/ | 0 | 0 | n/a | Site-wide searches for Ireland graduate hiring threads. |

## Search engines

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Google Search | submit | - | high | yes | https://www.google.com | 0 | 0 | n/a | Run the small targeted query groups in data/queries.json. Submit results with the query id. |
| Bing Search | submit | - | normal | yes | https://www.bing.com | 0 | 0 | n/a | Backup search engine for the same query groups. |
| DuckDuckGo | submit | - | normal | yes | https://duckduckgo.com | 0 | 0 | n/a | Backup search engine for site: queries. |
| Google Search (dated and location groups) | submit | - | normal | yes | https://www.google.com | 0 | 0 | n/a | Query groups with after:, before: and Irish city names. |

## Technical communities

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GitHub Issues and Discussions | submit | - | normal | yes | https://github.com/issues | 0 | 0 | n/a | Hiring posts and 'we are hiring' threads in issues and discussions. |
| GitHub Repositories (hiring) | submit | - | normal | yes | https://github.com/search | 0 | 0 | n/a | Search repositories and READMEs for Ireland hiring notices. |
| Hacker News | submit | - | normal | yes | https://news.ycombinator.com | 0 | 0 | n/a | Who is hiring threads and company hiring posts. |
| Y Combinator Work at a Startup | submit | - | high | yes | https://www.workatastartup.com | 0 | 0 | n/a | YC companies with Irish or remote-Ireland roles. |
| Wellfound | submit | - | normal | yes | https://wellfound.com | 0 | 0 | n/a | Startup job board. Check Ireland or remote-Ireland roles. |
| Irish startup directories | submit | - | normal | yes | https://www.techireland.org | 0 | 0 | n/a | TechIreland, Scale Ireland, Enterprise Ireland, Dogpatch Labs and NDRC portfolio pages. |
| Engineering blogs and hiring announcements | submit | - | normal | yes | https://news.ycombinator.com | 0 | 0 | n/a | Company engineering blogs, launch posts and hiring announcements that name Ireland teams. |
| New ATS and hiring source discovery | submit | - | normal | yes | https://github.com | 0 | 0 | n/a | Add newly found ATS, boards, directories, communities and recruiter platforms to this registry when found. |

## University, research and public sector

| Source | Access | Adapter | Priority | Enabled | URL | Candidates | New | Valid rate | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| University of Galway Careers | submit | - | normal | yes | https://www.universityofgalway.ie/careers/ | 0 | 0 | n/a | Research assistant, software, data and tech roles. |
| Trinity College Dublin Careers | submit | - | normal | yes | https://www.tcd.ie/careers/ | 0 | 0 | n/a | Graduate and research technology roles. |
| University College Dublin Careers | submit | - | normal | yes | https://www.ucd.ie/careers/ | 0 | 0 | n/a | Graduate and research technology roles. |
| Dublin City University Careers | submit | - | normal | yes | https://www.dcu.ie/careers | 0 | 0 | n/a | Graduate and research technology roles. |
| University of Limerick Careers | submit | - | normal | yes | https://www.ul.ie/careers | 0 | 0 | n/a | Graduate and research technology roles. |
| University College Cork Careers | submit | - | normal | yes | https://www.ucc.ie/en/careers/ | 0 | 0 | n/a | Graduate and research technology roles. |
| TU Dublin Careers | submit | - | normal | yes | https://www.tudublin.ie | 0 | 0 | n/a | Graduate and research technology roles. |
| Research Ireland and research centres | submit | - | normal | yes | https://researchireland.ie | 0 | 0 | n/a | Tyndall, Lero, CeADAR, Insight, Connect, Nimbus, Data Science Institute and other research roles. |
| Public Jobs and Government of Ireland | submit | - | normal | yes | https://www.publicjobs.ie | 0 | 0 | n/a | Civil service technology, data and ICT roles. |
| Enterprise Ireland | submit | - | normal | yes | https://www.enterpriseireland.ie | 0 | 0 | n/a | Agency tech roles and funded company hiring pages. |
| IDA Ireland | submit | - | normal | yes | https://www.idaireland.com | 0 | 0 | n/a | Agency roles and multinational employer discovery. |
| HSE and health technology | submit | - | normal | yes | https://www.hse.ie/eng/staff/jobs/ | 0 | 0 | n/a | Health tech, ICT and clinical engineering roles with a technical focus. |
