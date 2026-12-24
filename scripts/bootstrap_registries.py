#!/usr/bin/env python3
"""Initial seed of data/sources.json, data/queries.json and data/companies.json.

Run once to rebuild the seed registries. It overwrites learned query statuses and
source priorities, so do not rerun on a tuned copy.
"""
import json
import os
import sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(root, "data"), exist_ok=True)

sources = []


def add(id, name, category, url, access, adapter=None, enabled=True, priority="normal", notes=""):
    sources.append({"id": id, "name": name, "category": category, "url": url, "access": access,
                    "adapter": adapter, "enabled": enabled, "priority": priority, "notes": notes})


# Job platforms
add("linkedin-guest", "LinkedIn Jobs", "Job platforms", "https://ie.linkedin.com/jobs", "html", "linkedin-guest", True, "high", "Guest job search API and public job pages. Default sweep source. Use low volume.")
add("indeed-ie", "Indeed Ireland", "Job platforms", "https://ie.indeed.com", "submit", None, True, "high", "Discovery in manual sweeps. Submit the original employer or ATS URL.")
add("irishjobs-ie", "IrishJobs.ie", "Job platforms", "https://www.irishjobs.ie", "blocked", None, True, "high", "HTTP 403 to automated requests in the pilot. Manual sweep and submit the original URL.")
add("jobs-ie", "Jobs.ie", "Job platforms", "https://www.jobs.ie", "blocked", None, True, "normal", "Returned a JavaScript shell in the pilot. Manual sweep and submit the original URL.")
add("glassdoor-ie", "Glassdoor Ireland", "Job platforms", "https://www.glassdoor.ie", "submit", None, True, "normal", "Discovery only. Use the employer or ATS URL for verification.")
add("jobsireland", "JobsIreland", "Job platforms", "https://www.jobsireland.ie", "submit", None, True, "normal", "Public employment service job board. Discovery only.")
add("gradireland", "GradIreland", "Job platforms", "https://gradireland.com", "submit", None, True, "high", "Graduate job and internship board. Discovery only.")
add("prospects", "Prospects", "Job platforms", "https://www.prospects.ac.uk", "submit", None, True, "normal", "Graduate careers site. Check Ireland-located roles only.")
add("jobbio", "Jobbio", "Job platforms", "https://jobbio.com", "submit", None, True, "normal", "Discovery only.")
add("irishtalents", "IrishTalents", "Job platforms", "https://www.irishtalents.com", "submit", None, True, "normal", "Discovery only.")
add("getgot", "GetGot", "Job platforms", "https://getgot.io", "submit", None, True, "normal", "Discovery only.")
add("talent-com", "Talent.com", "Job platforms", "https://ie.talent.com", "submit", None, True, "normal", "Aggregator. Find the original posting.")
add("jooble", "Jooble", "Job platforms", "https://ie.jooble.org", "submit", None, True, "normal", "Aggregator. Find the original posting.")
add("adzuna", "Adzuna Ireland", "Job platforms", "https://www.adzuna.ie", "submit", None, True, "normal", "Aggregator with an API that needs a key. Manual sweep until a key is set.")
add("google-jobs", "Google Jobs", "Job platforms", "https://www.google.com/search?ibp=htl;jobs&q=graduate+software+engineer+Ireland", "submit", None, True, "normal", "Discovery only. Query groups are in queries.json.")

# 48 ATS platforms
ats = [
    ("greenhouse", "Greenhouse", "https://boards-api.greenhouse.io/v1/boards/{token}/jobs", "api", "greenhouse", True, "Public board and job API with full descriptions and posting dates."),
    ("workday", "Workday", "https://myworkdayjobs.com", "api", "workday", True, "Public CXS list and job detail API on each tenant; can return HTTP 429."),
    ("lever", "Lever", "https://api.lever.co/v0/postings/{token}?mode=json", "api", "lever", True, "Public postings API with full descriptions and creation times."),
    ("smartrecruiters", "SmartRecruiters", "https://api.smartrecruiters.com/v1/companies/{company}/postings", "api", "smartrecruiters", True, "Public postings API."),
    ("ashby", "Ashby", "https://api.ashbyhq.com/posting-api/job-board/{token}", "api", "ashby", True, "Public job board API."),
    ("teamtailor", "Teamtailor", "https://*.teamtailor.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("workable", "Workable", "https://apply.workable.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("personio", "Personio", "https://*.personio.de", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("icims", "iCIMS", "https://*.icims.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("successfactors", "SAP SuccessFactors", "https://*.successfactors.eu", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("oracle-recruiting", "Oracle Recruiting", "https://*.oraclecloud.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("recruitee-tellent", "Recruitee / Tellent", "https://*.recruitee.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("bamboohr", "BambooHR", "https://*.bamboohr.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("jobvite", "Jobvite", "https://jobs.jobvite.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("pinpoint", "Pinpoint", "https://*.pinpointhq.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("breezy-hr", "Breezy HR", "https://*.breezy.hr", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("rippling", "Rippling", "https://*.rippling.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("eightfold-ai", "Eightfold AI", "https://*.eightfold.ai", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("ukg", "UKG", "https://*.ukg.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("dayforce", "Dayforce", "https://*.dayforcehcm.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("oracle-taleo", "Oracle Taleo", "https://*.taleo.net", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("jazzhr", "JazzHR", "https://*.applytojob.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("zoho-recruit", "Zoho Recruit", "https://*.zohorecruit.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("adp-workforce-now", "ADP Workforce Now", "https://workforcenow.adp.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("bullhorn", "Bullhorn", "https://*.bullhornstaffing.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("applicantstack", "ApplicantStack", "https://*.applicantstack.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("applicantpro", "ApplicantPro", "https://*.applicantpro.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("comeet", "Comeet", "https://*.comeet.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("jobadder", "JobAdder", "https://*.jobadder.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("jobscore", "JobScore", "https://*.jobscore.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("jobsoid", "Jobsoid", "https://*.jobsoid.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("manatal", "Manatal", "https://*.manatal.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("fountain", "Fountain", "https://*.fountain.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("freshteam", "Freshteam", "https://*.freshteam.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("cornerstone-talentlink", "Cornerstone / TalentLink", "https://*.cornerstoneondemand.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("eploy", "Eploy", "https://*.eploy.co.uk", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("recruiterflow", "Recruiterflow", "https://*.recruiterflow.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("recruitive", "Recruitive", "https://*.recruiti.co.uk", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("talentlyft", "TalentLyft", "https://*.talentlyft.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("talentreef", "TalentReef", "https://*.talentreef.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("softgarden", "Softgarden", "https://*.softgarden.io", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("join", "JOIN", "https://join.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("gem", "Gem", "https://*.gem.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("cats", "CATS", "https://*.catsone.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("clayhr", "ClayHR", "https://*.clayhr.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("clockwork", "Clockwork", "https://*.clockwork.email", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("harbour-ats", "Harbour ATS", "https://*.harbourats.com", "submit", None, True, "Manual discovery. Submit the original posting URL."),
    ("homerun", "Homerun", "https://*.homerun.co", "submit", None, True, "Manual discovery. Submit the original posting URL."),
]
assert len(ats) == 48, len(ats)
for sid, name, url, access, adapter, enabled, notes in ats:
    add(sid, name, "ATS platforms", url, access, adapter, enabled, "high" if adapter else "normal", notes)

# Search engines
add("google-search", "Google Search", "Search engines", "https://www.google.com", "submit", None, True, "high", "Run the small targeted query groups in data/queries.json. Submit results with the query id.")
add("bing-search", "Bing Search", "Search engines", "https://www.bing.com", "submit", None, True, "normal", "Backup search engine for the same query groups.")
add("duckduckgo-search", "DuckDuckGo", "Search engines", "https://duckduckgo.com", "submit", None, True, "normal", "Backup search engine for site: queries.")
add("google-search-dated", "Google Search (dated and location groups)", "Search engines", "https://www.google.com", "submit", None, True, "normal", "Query groups with after:, before: and Irish city names.")

# Reddit
add("reddit-develeire", "r/DevelEire", "Reddit (discovery only)", "https://www.reddit.com/r/DevelEire/", "submit", None, True, "high", "Irish developer community. Look for hiring threads, referrals, internships and reopened graduate applications.")
add("reddit-ireland", "r/ireland", "Reddit (discovery only)", "https://www.reddit.com/r/ireland/", "submit", None, True, "normal", "General Irish community. Hiring posts and company mentions.")
add("reddit-cscareerquestions-eu", "r/cscareerquestionsEU", "Reddit (discovery only)", "https://www.reddit.com/r/cscareerquestionsEU/", "submit", None, True, "normal", "European tech careers. Filter for Ireland.")
add("reddit-itcareerquestions", "r/ITCareerQuestions", "Reddit (discovery only)", "https://www.reddit.com/r/ITCareerQuestions/", "submit", None, True, "normal", "IT and support careers. Filter for Ireland.")
add("reddit-search", "Reddit Search", "Reddit (discovery only)", "https://www.reddit.com/search/", "submit", None, True, "normal", "Site-wide searches for Ireland graduate hiring threads.")

# Technical communities
add("github-issues-discussions", "GitHub Issues and Discussions", "Technical communities", "https://github.com/issues", "submit", None, True, "normal", "Hiring posts and 'we are hiring' threads in issues and discussions.")
add("github-repos-hiring", "GitHub Repositories (hiring)", "Technical communities", "https://github.com/search", "submit", None, True, "normal", "Search repositories and READMEs for Ireland hiring notices.")
add("hacker-news", "Hacker News", "Technical communities", "https://news.ycombinator.com", "submit", None, True, "normal", "Who is hiring threads and company hiring posts.")
add("y-combinator", "Y Combinator Work at a Startup", "Technical communities", "https://www.workatastartup.com", "submit", None, True, "high", "YC companies with Irish or remote-Ireland roles.")
add("wellfound", "Wellfound", "Technical communities", "https://wellfound.com", "submit", None, True, "normal", "Startup job board. Check Ireland or remote-Ireland roles.")
add("startup-directories", "Irish startup directories", "Technical communities", "https://www.techireland.org", "submit", None, True, "normal", "TechIreland, Scale Ireland, Enterprise Ireland, Dogpatch Labs and NDRC portfolio pages.")
add("engineering-blogs", "Engineering blogs and hiring announcements", "Technical communities", "https://news.ycombinator.com", "submit", None, True, "normal", "Company engineering blogs, launch posts and hiring announcements that name Ireland teams.")
add("github-new-ats", "New ATS and hiring source discovery", "Technical communities", "https://github.com", "submit", None, True, "normal", "Add newly found ATS, boards, directories, communities and recruiter platforms to this registry when found.")

# Universities, research and public sector
for sid, name, url, notes in [
    ("university-galway", "University of Galway Careers", "https://www.universityofgalway.ie/careers/", "Research assistant, software, data and tech roles."),
    ("trinity-careers", "Trinity College Dublin Careers", "https://www.tcd.ie/careers/", "Graduate and research technology roles."),
    ("ucd-careers", "University College Dublin Careers", "https://www.ucd.ie/careers/", "Graduate and research technology roles."),
    ("dcu-careers", "Dublin City University Careers", "https://www.dcu.ie/careers", "Graduate and research technology roles."),
    ("ul-careers", "University of Limerick Careers", "https://www.ul.ie/careers", "Graduate and research technology roles."),
    ("ucc-careers", "University College Cork Careers", "https://www.ucc.ie/en/careers/", "Graduate and research technology roles."),
    ("tudublin-careers", "TU Dublin Careers", "https://www.tudublin.ie", "Graduate and research technology roles."),
    ("research-ireland", "Research Ireland and research centres", "https://researchireland.ie", "Tyndall, Lero, CeADAR, Insight, Connect, Nimbus, Data Science Institute and other research roles."),
    ("publicjobs", "Public Jobs and Government of Ireland", "https://www.publicjobs.ie", "Civil service technology, data and ICT roles."),
    ("enterprise-ireland", "Enterprise Ireland", "https://www.enterpriseireland.ie", "Agency tech roles and funded company hiring pages."),
    ("ida-ireland", "IDA Ireland", "https://www.idaireland.com", "Agency roles and multinational employer discovery."),
    ("hse-careers", "HSE and health technology", "https://www.hse.ie/eng/staff/jobs/", "Health tech, ICT and clinical engineering roles with a technical focus."),
]:
    add(sid, name, "University, research and public sector", url, "submit", None, True, "normal", notes)

add("employer-career-pages", "Employer career pages", "Employer career pages", "companies.md", "submit", None, True, "high", "Large tech, multinationals, SaaS, fintech, cyber, cloud, AI, data, semiconductors, telecoms, consultancies, Irish startups, foreign firms with Irish offices, banks and insurers, health tech, aviation tech, e-commerce and gaming. See companies.md.")

json.dump({"sources": sources}, open(os.path.join(root, "data", "sources.json"), "w"), indent=2)

# Queries
queries = []


def q(id, group, engine, text, location="", status="active", notes="", adapter=None):
    queries.append({"id": id, "group": group, "adapter": adapter or engine, "engine": engine, "query": text,
                    "location": location, "enabled": True, "status": status, "interval_hours": 2, "notes": notes})


li = [
    ("linkedin-graduate-software", "graduate software engineer"),
    ("linkedin-new-grad-software", "new grad software engineer"),
    ("linkedin-junior-developer", "junior developer"),
    ("linkedin-junior-software", "junior software engineer"),
    ("linkedin-software-intern", "software engineer intern"),
    ("linkedin-graduate-data-analyst", "graduate data analyst"),
    ("linkedin-graduate-data-engineer", "graduate data engineer"),
    ("linkedin-junior-data-analyst", "junior data analyst"),
    ("linkedin-graduate-devops", "graduate devops engineer"),
    ("linkedin-junior-cloud", "junior cloud engineer"),
    ("linkedin-graduate-cyber", "graduate cybersecurity analyst"),
    ("linkedin-junior-security", "junior security engineer"),
    ("linkedin-graduate-qa", "graduate qa engineer"),
    ("linkedin-junior-test", "junior test engineer"),
    ("linkedin-graduate-ai", "graduate ai engineer"),
    ("linkedin-junior-ml", "junior machine learning engineer"),
    ("linkedin-associate-software", "associate software engineer"),
    ("linkedin-associate-data", "associate data engineer"),
    ("linkedin-software-engineer-i", "software engineer I"),
    ("linkedin-graduate-fullstack", "graduate full stack developer"),
    ("linkedin-junior-backend", "junior backend developer"),
    ("linkedin-junior-frontend", "junior frontend developer"),
    ("linkedin-graduate-tech-support", "graduate technical support"),
    ("linkedin-junior-it-support", "junior IT support"),
    ("linkedin-graduate-sysadmin", "graduate systems administrator"),
    ("linkedin-graduate-embedded", "graduate embedded software engineer"),
    ("linkedin-graduate-fintech", "graduate fintech software"),
    ("linkedin-associate-solutions", "associate solutions engineer"),
    ("linkedin-trainee-developer", "trainee software developer"),
    ("linkedin-early-career", "early career software engineer"),
    ("linkedin-university-graduate", "university graduate software"),
    ("linkedin-graduate-programme", "technology graduate programme"),
]
for qid, text in li:
    q(qid, "LinkedIn guest", "linkedin-guest", text, "Ireland", adapter="linkedin-guest", notes="Keyword sweep against LinkedIn guest search for Ireland.")

se = [
    ("google-gh-graduate-dublin", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "graduate" "Dublin"'),
    ("google-gh-intern-dublin", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "intern" "Dublin"'),
    ("google-gh-junior-cork", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "junior" "Cork"'),
    ("google-gh-newgrad-galway", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "new grad" "Galway"'),
    ("google-gh-associate-ireland", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "associate software engineer" "Ireland"'),
    ("google-gh-entry-ireland", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "software engineer" "entry level" "Ireland"'),
    ("google-gh-old-domain-graduate", "Search engine - Greenhouse", "google", 'site:boards.greenhouse.io "graduate software" "Ireland"'),
    ("google-gh-graduate-data", "Search engine - Greenhouse", "google", 'site:job-boards.greenhouse.io "graduate data" "Dublin"'),
    ("google-lever-graduate-dublin", "Search engine - Lever", "google", 'site:jobs.lever.co "graduate" "Dublin"'),
    ("google-lever-associate-dublin", "Search engine - Lever", "google", 'site:jobs.lever.co "associate" "Dublin" "engineer"'),
    ("google-lever-intern-ireland", "Search engine - Lever", "google", 'site:jobs.lever.co "intern" "Ireland"'),
    ("google-lever-junior-cork", "Search engine - Lever", "google", 'site:jobs.lever.co "junior" "Cork"'),
    ("google-lever-graduate-galway", "Search engine - Lever", "google", 'site:jobs.lever.co "graduate" "Galway"'),
    ("google-lever-data-analyst", "Search engine - Lever", "google", 'site:jobs.lever.co "junior data" "Dublin"'),
    ("google-ashby-graduate-dublin", "Search engine - Ashby", "google", 'site:jobs.ashbyhq.com "graduate" "Dublin"'),
    ("google-ashby-graduate-ireland", "Search engine - Ashby", "google", 'site:jobs.ashbyhq.com "graduate" "Ireland"'),
    ("google-ashby-intern-dublin", "Search engine - Ashby", "google", 'site:jobs.ashbyhq.com "intern" "Dublin"'),
    ("google-ashby-junior-remote", "Search engine - Ashby", "google", 'site:jobs.ashbyhq.com "junior" "remote Ireland"'),
    ("google-ashby-early-career", "Search engine - Ashby", "google", 'site:jobs.ashbyhq.com "early career" "Ireland"'),
    ("google-workday-graduate-software", "Search engine - Workday", "google", 'site:myworkdayjobs.com "graduate software" "Dublin"'),
    ("google-workday-intern-dublin", "Search engine - Workday", "google", 'site:myworkdayjobs.com "intern" "Dublin"'),
    ("google-workday-junior-ireland", "Search engine - Workday", "google", 'site:myworkdayjobs.com "junior" "Ireland"'),
    ("google-workday-new-graduate", "Search engine - Workday", "google", 'site:myworkdayjobs.com "new graduate" "Ireland"'),
    ("google-workday-associate-engineer", "Search engine - Workday", "google", 'site:myworkdayjobs.com "associate engineer" "Dublin"'),
    ("google-sr-graduate-dublin", "Search engine - SmartRecruiters", "google", 'site:jobs.smartrecruiters.com "graduate" "Dublin"'),
    ("google-sr-intern-ireland", "Search engine - SmartRecruiters", "google", 'site:jobs.smartrecruiters.com "intern" "Ireland"'),
    ("google-sr-junior-developer", "Search engine - SmartRecruiters", "google", 'site:jobs.smartrecruiters.com "junior developer" "Ireland"'),
    ("google-sr-associate-data", "Search engine - SmartRecruiters", "google", 'site:jobs.smartrecruiters.com "associate data" "Dublin"'),
    ("google-careers-grad-software-dublin", "Search engine - Career pages", "google", '"graduate software engineer" "Dublin" -site:linkedin.com'),
    ("google-careers-junior-developer-cork", "Search engine - Career pages", "google", '"junior developer" "Cork" -site:linkedin.com'),
    ("google-careers-grad-data-galway", "Search engine - Career pages", "google", '"graduate data analyst" "Galway" -site:linkedin.com'),
    ("google-careers-intern-ireland", "Search engine - Career pages", "google", '"software engineer intern" "Ireland" -site:linkedin.com'),
    ("google-careers-tech-graduate-programme", "Search engine - Career pages", "google", '"technology graduate programme" "Dublin" -site:linkedin.com'),
    ("google-careers-early-career", "Search engine - Career pages", "google", '"early career" "software engineer" "Ireland" -site:linkedin.com'),
    ("google-careers-associate-ireland", "Search engine - Career pages", "google", '"associate software engineer" "Ireland" -site:linkedin.com'),
    ("google-fresh-gh-after", "Search engine - Fresh dated", "google", 'site:job-boards.greenhouse.io "graduate" "Dublin" after:2026-12-20'),
    ("google-fresh-lever-after", "Search engine - Fresh dated", "google", 'site:jobs.lever.co "associate" "Dublin" after:2026-12-20'),
    ("google-fresh-ashby-after", "Search engine - Fresh dated", "google", 'site:jobs.ashbyhq.com "graduate" "Ireland" after:2026-12-20'),
    ("google-fresh-careers-window", "Search engine - Fresh dated", "google", '"graduate software engineer" "Ireland" after:2026-12-01 before:2026-12-31'),
    ("google-fresh-junior-window", "Search engine - Fresh dated", "google", '"junior software developer" "Dublin" after:2026-12-01 before:2026-12-31'),
    ("google-fresh-workday-window", "Search engine - Fresh dated", "google", 'site:myworkdayjobs.com "graduate" "Ireland" after:2026-12-01 before:2026-12-31'),
    ("google-place-cork-grad", "Search engine - Non-Dublin", "google", '"graduate software engineer" "Cork"'),
    ("google-place-galway-grad", "Search engine - Non-Dublin", "google", '"graduate software engineer" "Galway"'),
    ("google-place-limerick-junior", "Search engine - Non-Dublin", "google", '"junior developer" "Limerick"'),
    ("google-place-waterford-grad", "Search engine - Non-Dublin", "google", '"graduate developer" "Waterford"'),
    ("google-place-athlone-junior", "Search engine - Non-Dublin", "google", '"junior software engineer" "Athlone"'),
    ("google-place-sligo-grad", "Search engine - Non-Dublin", "google", '"graduate engineer" "Sligo" "software"'),
    ("google-place-kilkenny-grad", "Search engine - Non-Dublin", "google", '"graduate software" "Kilkenny"'),
    ("google-place-kerry-junior", "Search engine - Non-Dublin", "google", '"junior developer" "Kerry"'),
    ("google-place-donegal-grad", "Search engine - Non-Dublin", "google", '"graduate developer" "Donegal"'),
    ("google-place-ireland-entry", "Search engine - Non-Dublin", "google", '"entry level developer" "Ireland" -site:linkedin.com'),
    ("google-place-remote-ireland", "Search engine - Non-Dublin", "google", '"graduate software engineer" "remote" "Ireland"'),
    ("google-sponsor-software-dublin", "Search engine - Sponsorship signals", "google", '"software engineer" "visa sponsorship" "Dublin"'),
    ("google-sponsor-graduate-permit", "Search engine - Sponsorship signals", "google", '"graduate" "employment permit" "Ireland" "engineer"'),
    ("google-sponsor-critical-skills", "Search engine - Sponsorship signals", "google", '"critical skills employment permit" "software engineer" "Dublin"'),
    ("google-sponsor-stamp1g", "Search engine - Sponsorship signals", "google", '"stamp 1G" "software engineer" "Dublin"'),
]
for qid, group, engine, text in se:
    q(qid, group, engine, text, "Ireland", notes="Manual search-engine sweep. Submit each hit with this query id so the scoreboard learns.")

reddit = [
    ("reddit-develeire-hiring-grad", "Reddit discovery", 'site:reddit.com/r/DevelEire "hiring" "graduate"'),
    ("reddit-develeire-internship", "Reddit discovery", 'site:reddit.com/r/DevelEire "internship" 2027'),
    ("reddit-develeire-grad-application", "Reddit discovery", 'site:reddit.com/r/DevelEire "graduate" "application"'),
    ("reddit-ireland-software-jobs", "Reddit discovery", 'site:reddit.com/r/ireland "jobs" "software" "graduate"'),
    ("reddit-cseu-dublin-grad", "Reddit discovery", 'site:reddit.com/r/cscareerquestionsEU "Dublin" "graduate"'),
    ("reddit-referral-grad-software", "Reddit discovery", 'site:reddit.com "Ireland" "graduate software" "referral"'),
    ("reddit-junior-hiring-dublin", "Reddit discovery", 'site:reddit.com "Dublin" "hiring" "junior developer"'),
    ("reddit-reopened-graduate", "Reddit discovery", 'site:reddit.com "Ireland" "reopened" "graduate" "application"'),
]
for qid, group, text in reddit:
    q(qid, group, "reddit", text, "Ireland", notes="Discovery only. Find the original employer or ATS link before submitting.")

comm = [
    ("google-github-hiring-dublin", "Technical communities", 'site:github.com "we are hiring" "Dublin" "engineer"'),
    ("google-hn-hiring-dublin", "Technical communities", 'site:news.ycombinator.com "hiring" "Dublin"'),
    ("google-hn-ireland-intern", "Technical communities", 'site:news.ycombinator.com "Ireland" "intern"'),
    ("google-yc-dublin", "Technical communities", 'site:ycombinator.com/companies "Dublin"'),
    ("google-hn-whoishiring-dublin", "Technical communities", '"Who is hiring" "Dublin" "software"'),
    ("google-workable-graduate-ireland", "Technical communities", 'site:apply.workable.com "graduate" "Ireland"'),
    ("google-workable-graduate-dublin", "Technical communities", 'site:jobs.workable.com "graduate" "Dublin"'),
    ("google-teamtailor-graduate-ireland", "Technical communities", 'site:teamtailor.com "graduate software" "Ireland"'),
    ("google-recruitee-graduate-dublin", "Technical communities", 'site:recruitee.com "graduate" "Dublin"'),
    ("google-personio-graduate-ireland", "Technical communities", 'site:*.personio.de "graduate" "Ireland"'),
]
for qid, group, text in comm:
    q(qid, group, "google", text, "Ireland", notes="Technical community or smaller ATS discovery. Submit the original posting.")

uni = [
    ("google-university-galway-research", "University and public sector", 'site:universityofgalway.ie "research assistant" "software"'),
    ("google-university-galway-tech", "University and public sector", '"University of Galway" "research assistant" "software"'),
    ("google-trinity-tech", "University and public sector", 'site:tcd.ie careers "software" "research"'),
    ("google-ucd-tech", "University and public sector", 'site:ucd.ie careers "software" "research"'),
    ("google-publicjobs-software", "University and public sector", 'site:publicjobs.ie "software" "graduate"'),
    ("google-publicjobs-developer", "University and public sector", 'site:publicjobs.ie "developer"'),
    ("google-research-centres", "University and public sector", '"Tyndall" OR "Lero" OR "CeADAR" "research" "software" Ireland'),
]
for qid, group, text in uni:
    q(qid, group, "google", text, "Ireland", notes="University, research and public sector discovery. Check entry-level suitability in the description.")

json.dump({"queries": queries}, open(os.path.join(root, "data", "queries.json"), "w"), indent=2)

# Companies
companies = []


def c(name, category, tier, domain="", ats=None, ats_verified=False, careers="", locations=None, aliases=None, notes=""):
    companies.append({
        "name": name, "aliases": aliases or [], "domain": domain, "tier": tier, "category": category,
        "ats": ats, "ats_verified": ats_verified, "careers_url": careers,
        "locations": locations or [], "discovered_at": "2026-12-24", "discovered_via": "seed",
        "needs_discovery": not ats_verified, "active": True, "notes": notes,
    })


c("Stripe", "Global tech and fintech", 1, "stripe.com", {"type": "greenhouse", "token": "stripe"}, True, "https://stripe.com/jobs", ["Dublin"])
c("Intercom", "SaaS and customer support software", 1, "intercom.com", {"type": "greenhouse", "token": "intercom"}, True, "https://www.intercom.com/careers", ["Dublin"])
c("Datadog", "Cloud observability", 1, "datadoghq.com", {"type": "greenhouse", "token": "datadog"}, True, "https://careers.datadoghq.com", ["Dublin"])
c("Dropbox", "Cloud storage and collaboration", 1, "dropbox.com", {"type": "greenhouse", "token": "dropbox"}, True, "https://jobs.dropbox.com", ["Dublin"])
c("Pinterest", "Consumer technology", 1, "pinterest.com", {"type": "greenhouse", "token": "pinterest"}, True, "https://www.pinterestcareers.com", ["Dublin"], ["Pinterest Careers"])
c("MongoDB", "Database and developer tools", 1, "mongodb.com", {"type": "greenhouse", "token": "mongodb"}, True, "https://www.mongodb.com/careers", ["Dublin"])
c("Typeform", "SaaS and forms", 2, "typeform.com", {"type": "greenhouse", "token": "typeform"}, True, "https://www.typeform.com/careers", ["Dublin", "Remote Ireland"])
c("Okta", "Identity and cybersecurity", 1, "okta.com", {"type": "greenhouse", "token": "okta"}, True, "https://www.okta.com/company/careers", ["Dublin", "Remote Ireland"])
c("Twilio", "Communications cloud", 1, "twilio.com", {"type": "greenhouse", "token": "twilio"}, True, "https://www.twilio.com/en-us/company/careers", ["Dublin", "Remote Ireland"])
c("GitLab", "DevOps platform", 1, "gitlab.com", {"type": "greenhouse", "token": "gitlab"}, True, "https://about.gitlab.com/jobs", ["Remote Ireland"])
c("Elastic", "Search and observability", 1, "elastic.co", {"type": "greenhouse", "token": "elastic"}, True, "https://jobs.elastic.co", ["Dublin", "Remote Ireland"])
c("Reddit", "Consumer technology", 1, "reddit.com", {"type": "greenhouse", "token": "reddit"}, True, "https://redditinc.com/careers", ["Dublin", "Remote Ireland"])
c("Coinbase", "Crypto and blockchain", 1, "coinbase.com", {"type": "greenhouse", "token": "coinbase"}, True, "https://www.coinbase.com/careers", ["Dublin", "Remote Ireland"])
c("Figma", "Design tools", 1, "figma.com", {"type": "greenhouse", "token": "figma"}, True, "https://www.figma.com/careers", ["Dublin"])
c("Asana", "Work management SaaS", 1, "asana.com", {"type": "greenhouse", "token": "asana"}, True, "https://asana.com/jobs", ["Dublin", "Remote Ireland"])
c("Fivetran", "Data integration", 1, "fivetran.com", {"type": "greenhouse", "token": "fivetran"}, True, "https://www.fivetran.com/careers", ["Dublin"])
c("Dun & Bradstreet", "Data and analytics", 1, "dnb.com", {"type": "lever", "token": "dnb"}, True, "https://www.dnb.com/careers.html", ["Dublin"], ["Dun and Bradstreet", "dnb"])
c("Notion", "Productivity SaaS", 1, "notion.so", {"type": "ashby", "token": "notion"}, True, "https://www.notion.com/careers", ["Dublin", "Remote Ireland"])
c("Harvey", "Legal AI", 2, "harvey.ai", {"type": "ashby", "token": "harvey"}, True, "https://www.harvey.ai/careers", ["Dublin", "Remote Ireland"])
c("Salesforce", "Enterprise software", 1, "salesforce.com", {"type": "workday", "host": "salesforce.wd12.myworkdayjobs.com", "tenant": "salesforce", "site": "External_Career_Site"}, True, "https://careers.salesforce.com", ["Dublin"])
c("State Street", "Financial services technology", 1, "statestreet.com", {"type": "workday", "host": "statestreet.wd1.myworkdayjobs.com", "tenant": "statestreet", "site": "Global"}, True, "https://careers.statestreet.com", ["Dublin", "Kilkenny", "Cork"])
c("Analog Devices", "Semiconductors and embedded", 1, "analog.com", {"type": "workday", "host": "analogdevices.wd1.myworkdayjobs.com", "tenant": "analogdevices", "site": "External"}, True, "https://careers.analog.com", ["Limerick", "Cork"])
c("Medtronic", "Medtech and embedded software", 1, "medtronic.com", {"type": "workday", "host": "medtronic.wd1.myworkdayjobs.com", "tenant": "medtronic", "site": "MedtronicCareers"}, True, "https://jobs.medtronic.com", ["Galway", "Dublin"])

known = [
    ("Google", "Global tech", 1, "google.com", "https://careers.google.com", ["Dublin"]),
    ("Microsoft", "Global tech", 1, "microsoft.com", "https://jobs.careers.microsoft.com", ["Dublin"]),
    ("Meta", "Global tech", 1, "meta.com", "https://www.metacareers.com", ["Dublin"]),
    ("Apple", "Global tech", 1, "apple.com", "https://www.apple.com/careers", ["Cork", "Dublin"]),
    ("Amazon", "Global tech and cloud", 1, "amazon.com", "https://www.amazon.jobs", ["Dublin", "Cork"]),
    ("LinkedIn", "Global tech", 1, "linkedin.com", "https://careers.linkedin.com", ["Dublin"]),
    ("Intel", "Semiconductors", 1, "intel.com", "https://www.intel.com/content/www/us/en/jobs.html", ["Leixlip", "Shannon"]),
    ("IBM", "Enterprise tech and consulting", 1, "ibm.com", "https://www.ibm.com/careers", ["Dublin", "Cork", "Galway"]),
    ("Oracle", "Enterprise software and cloud", 1, "oracle.com", "https://www.oracle.com/careers", ["Dublin", "Cork"]),
    ("SAP", "Enterprise software", 1, "sap.com", "https://jobs.sap.com", ["Dublin", "Galway"]),
    ("Workday", "Enterprise SaaS", 1, "workday.com", "https://www.workday.com/en-ie/company/careers.html", ["Dublin"]),
    ("ServiceNow", "Enterprise SaaS", 1, "servicenow.com", "https://careers.servicenow.com", ["Dublin"]),
    ("Adobe", "Software", 1, "adobe.com", "https://careers.adobe.com", ["Dublin"]),
    ("Cisco", "Networking", 1, "cisco.com", "https://jobs.cisco.com", ["Dublin", "Galway"]),
    ("Dell Technologies", "Hardware and cloud", 1, "dell.com", "https://jobs.dell.com", ["Cork", "Dublin"]),
    ("Hewlett Packard Enterprise", "Infrastructure and cloud", 1, "hpe.com", "https://careers.hpe.com", ["Galway", "Dublin"]),
    ("Qualcomm", "Semiconductors", 1, "qualcomm.com", "https://careers.qualcomm.com", ["Cork"]),
    ("Arm", "Semiconductors", 1, "arm.com", "https://careers.arm.com", ["Galway"]),
    ("Synopsys", "Semiconductor software", 1, "synopsys.com", "https://careers.synopsys.com", ["Dublin"]),
    ("Cadence", "Semiconductor software", 1, "cadence.com", "https://www.cadence.com/en_US/home/company/careers.html", ["Dublin", "Cork"]),
    ("Fidelity Investments", "Fintech and financial services", 1, "fidelity.com", "https://jobs.fidelity.com", ["Dublin", "Galway"]),
    ("JPMorgan Chase", "Financial services technology", 1, "jpmorganchase.com", "https://careers.jpmorgan.com", ["Dublin", "Limerick"]),
    ("Mastercard", "Payments technology", 1, "mastercard.com", "https://careers.mastercard.com", ["Dublin"]),
    ("Visa", "Payments technology", 1, "visa.com", "https://corporate.visa.com/en/jobs.html", ["Dublin"]),
    ("PayPal", "Payments technology", 1, "paypal.com", "https://careers.pypl.com", ["Dublin", "Limerick"]),
    ("Revolut", "Fintech", 1, "revolut.com", "https://www.revolut.com/careers", ["Dublin", "Remote Ireland"]),
    ("Workhuman", "HR technology SaaS", 1, "workhuman.com", "https://www.workhuman.com/careers", ["Dublin", "Galway"]),
    ("Genesys", "Cloud contact centre", 1, "genesys.com", "https://careers.genesys.com", ["Galway", "Dublin"]),
    ("Proofpoint", "Cybersecurity", 1, "proofpoint.com", "https://www.proofpoint.com/us/company/careers", ["Cork", "Dublin"]),
    ("Tenable", "Cybersecurity", 1, "tenable.com", "https://www.tenable.com/careers", ["Dublin", "Remote Ireland"]),
    ("CyberArk", "Cybersecurity", 1, "cyberark.com", "https://www.cyberark.com/careers", ["Dublin"]),
    ("Rapid7", "Cybersecurity", 1, "rapid7.com", "https://careers.rapid7.com", ["Dublin"]),
    ("Bank of Ireland", "Banking technology", 1, "bankofireland.com", "https://careers.bankofireland.com", ["Dublin", "Cork", "Galway", "Kilkenny"]),
    ("AIB", "Banking technology", 1, "aib.ie", "https://careers.aib.ie", ["Dublin", "Cork", "Galway", "Limerick", "Athlone"]),
    ("PTSB", "Banking technology", 2, "ptsb.ie", "https://www.ptsb.ie/careers", ["Dublin", "Cork"]),
    ("Irish Life", "Insurance and fintech", 2, "irishlife.ie", "https://www.irishlife.ie/careers", ["Dublin", "Waterford"]),
    ("Aviva", "Insurance technology", 1, "aviva.ie", "https://www.aviva.ie/careers", ["Dublin", "Galway"]),
    ("Zurich", "Insurance technology", 1, "zurich.ie", "https://www.zurich.com/en/careers", ["Dublin"]),
    ("Allianz", "Insurance technology", 2, "allianz.ie", "https://www.allianz.ie/careers", ["Dublin", "Galway"]),
    ("AIG", "Insurance technology", 1, "aig.com", "https://www.aig.com/careers", ["Dublin"]),
    ("Kerry Group", "Food and agri technology", 2, "kerry.com", "https://www.kerry.com/careers", ["Naas", "Listowel", "Cork"]),
    ("Glanbia", "Food and agri technology", 2, "glanbia.com", "https://www.glanbia.com/careers", ["Kilkenny", "Dublin"]),
    ("Ergo", "Irish IT consultancy", 2, "ergo.ie", "https://www.ergo.ie/careers", ["Dublin", "Cork"]),
    ("Version 1", "Irish IT consultancy", 1, "version1.com", "https://www.version1.com/careers", ["Dublin", "Cork", "Galway", "Waterford", "Athlone"]),
    ("Kainos", "Digital technology consultancy", 1, "kainos.com", "https://www.kainos.com/careers", ["Dublin", "Belfast"]),
    ("Accenture", "Technology consultancy", 1, "accenture.com", "https://www.accenture.com/ie-en/careers", ["Dublin", "Cork"]),
    ("Deloitte", "Technology and professional services", 1, "deloitte.ie", "https://www.deloitte.com/ie/en/careers.html", ["Dublin", "Cork", "Galway", "Limerick"]),
    ("PwC", "Technology and professional services", 1, "pwc.ie", "https://www.pwc.ie/careers.html", ["Dublin", "Cork", "Galway", "Limerick", "Waterford"]),
    ("EY", "Technology and professional services", 1, "ey.com", "https://www.ey.com/en_ie/careers", ["Dublin", "Cork", "Galway", "Limerick"]),
    ("Capgemini", "Technology consultancy", 1, "capgemini.com", "https://www.capgemini.com/careers", ["Dublin", "Cork"]),
    ("DXC Technology", "IT services", 1, "dxc.com", "https://dxc.com/us/en/careers", ["Dublin", "Cork", "Galway"]),
    ("Tata Consultancy Services", "IT services", 1, "tcs.com", "https://www.tcs.com/careers", ["Dublin", "Cork", "Galway"]),
    ("BT Ireland", "Telecoms and networks", 1, "bt.com", "https://www.bt.com/careers", ["Dublin", "Cork"]),
    ("Vodafone Ireland", "Telecoms", 1, "vodafone.ie", "https://careers.vodafone.com", ["Dublin", "Remote Ireland"]),
    ("Three Ireland", "Telecoms", 2, "three.ie", "https://www.three.ie/careers", ["Dublin", "Limerick"]),
    ("Eir", "Telecoms", 2, "eir.ie", "https://www.eir.ie/careers", ["Dublin", "Athlone"]),
    ("ESB", "Energy technology", 2, "esb.ie", "https://www.esb.ie/careers", ["Dublin", "Cork"]),
    ("EirGrid", "Energy technology", 2, "eirgrid.ie", "https://www.eirgrid.ie/careers", ["Dublin", "Cork"]),
    ("Ryanair Labs", "Aviation technology", 2, "ryanair.com", "https://careers.ryanair.com", ["Dublin", "Swords"]),
    ("Aer Lingus", "Aviation technology", 2, "aerlingus.com", "https://www.aerlingus.com/careers", ["Dublin", "Cork"]),
    ("Datalex", "Travel technology", 2, "datalex.com", "https://www.datalex.com/careers", ["Dublin"]),
    ("Amadeus", "Travel technology", 1, "amadeus.com", "https://amadeus.com/en/careers", ["Dublin"]),
    ("SITA", "Aviation technology", 1, "sita.aero", "https://www.sita.aero/careers", ["Dublin", "Cork"]),
    ("Daon", "Identity and biometrics", 2, "daon.com", "https://www.daon.com/careers", ["Dublin"]),
    ("Ocuco", "Retail and optical software", 2, "ocuco.com", "https://www.ocuco.com/careers", ["Dublin"]),
    ("Poppulo", "Employee communications SaaS", 2, "poppulo.com", "https://www.poppulo.com/careers", ["Cork"]),
    ("Teamwork", "SaaS", 2, "teamwork.com", "https://www.teamwork.com/careers", ["Cork", "Remote Ireland"]),
    ("Phorest", "SaaS", 2, "phorest.com", "https://www.phorest.com/careers", ["Dublin", "Remote Ireland"]),
    ("Wayflyer", "Fintech", 2, "wayflyer.com", "https://www.wayflyer.com/careers", ["Dublin"]),
    ("LetsGetChecked", "Health technology", 2, "letsgetchecked.com", "https://www.letsgetchecked.com/careers", ["Dublin", "Remote Ireland"]),
    ("HealthBeacon", "Health technology", 2, "healthbeacon.com", "https://www.healthbeacon.com/careers", ["Dublin"]),
    ("SilverCloud Health", "Digital health", 2, "silvercloudhealth.com", "https://www.silvercloudhealth.com/careers", ["Dublin"]),
    ("Collins Aerospace", "Aerospace and embedded software", 1, "collinsaerospace.com", "https://www.rtx.com/careers", ["Cork"], ["Collins Aerospace Ireland"]),
    ("Xperi", "Consumer technology and media software", 1, "xperi.com", "https://www.xperi.com/careers", ["Galway"]),
    ("Viatel", "Telecoms and cloud", 2, "viatel.ie", "https://www.viatel.ie/careers", ["Dublin", "Cork"]),
    ("Digiweb", "Telecoms and cloud", 2, "digiweb.ie", "https://www.digiweb.ie/careers", ["Dublin", "Dundalk"]),
    ("Blacknight", "Hosting and domains", 3, "blacknight.com", "https://www.blacknight.com/careers", ["Carlow"]),
    ("AMCS Group", "Environmental software", 2, "amcsgroup.com", "https://www.amcsgroup.com/careers", ["Limerick"]),
    ("SL Controls", "Industrial automation and software", 2, "slcontrols.com", "https://www.slcontrols.com/careers", ["Sligo", "Limerick"]),
    ("Horizon Quantum Computing", "Quantum software", 2, "horizonquantum.com", "https://www.horizonquantum.com/careers", ["Dublin"]),
    ("Equal1", "Quantum hardware and software", 2, "equal1.com", "https://www.equal1.com/careers", ["Dublin"]),
    ("Provizio", "Automotive software and sensors", 2, "provizio.com", "https://www.provizio.com/careers", ["Limerick"]),
    ("Kore", "IoT software", 1, "korewireless.com", "https://www.korewireless.com/careers", ["Dublin"]),
    ("Tines", "Security automation", 2, "tines.com", "https://www.tines.com/careers", ["Dublin"]),
    ("MyWallSt", "Fintech", 2, "mywallst.com", "https://www.mywallst.com/careers", ["Dublin", "Cork"]),
    ("MEG Support Tools", "Healthcare software", 3, "megsupporttools.com", "https://www.megsupporttools.com/careers", ["Dublin"]),
    ("Cubic Telecom", "Connected car software", 2, "cubictelecom.com", "https://www.cubictelecom.com/careers", ["Dublin"]),
    ("Pramerica", "Insurance technology", 2, "pramerica.ie", "https://www.pramerica.ie/careers", ["Letterkenny"]),
    ("Optum", "Healthcare technology", 1, "optum.com", "https://careers.unitedhealthgroup.com", ["Dublin", "Limerick", "Waterford"]),
    ("Trinity College Dublin", "University and research", 2, "tcd.ie", "https://www.tcd.ie/careers/", ["Dublin"]),
    ("University College Dublin", "University and research", 2, "ucd.ie", "https://www.ucd.ie/careers/", ["Dublin"]),
    ("University of Galway", "University and research", 2, "universityofgalway.ie", "https://www.universityofgalway.ie/careers/", ["Galway"]),
    ("University of Limerick", "University and research", 2, "ul.ie", "https://www.ul.ie/careers", ["Limerick"]),
    ("University College Cork", "University and research", 2, "ucc.ie", "https://www.ucc.ie/en/careers/", ["Cork"]),
    ("Dublin City University", "University and research", 2, "dcu.ie", "https://www.dcu.ie/careers", ["Dublin"]),
    ("Tyndall National Institute", "Research institute", 2, "tyndall.ie", "https://www.tyndall.ie/careers", ["Cork"]),
    ("Lero", "Research institute", 2, "lero.ie", "https://www.lero.ie/careers", ["Limerick", "Galway", "Dublin", "Cork"]),
    ("CeADAR", "Research institute", 2, "ceadar.ie", "https://www.ceadar.ie/careers", ["Dublin"]),
    ("Insight SFI Centre", "Research institute", 2, "insight-centre.org", "https://www.insight-centre.org/careers", ["Galway", "Dublin", "Cork", "Limerick"]),
    ("Nimbus Research Centre", "Research institute", 2, "nimbus.mtu.ie", "https://www.nimbus.mtu.ie", ["Cork"]),
    ("Public Jobs", "Government technology", 2, "publicjobs.ie", "https://www.publicjobs.ie", ["Dublin", "Nationwide"]),
    ("Enterprise Ireland", "Government agency", 2, "enterpriseireland.ie", "https://www.enterpriseireland.ie/careers", ["Dublin", "Nationwide"]),
    ("IDA Ireland", "Government agency", 2, "idaireland.com", "https://www.idaireland.com/careers", ["Dublin"]),
    ("HSE", "Health technology", 2, "hse.ie", "https://www.hse.ie/eng/staff/jobs/", ["Nationwide"]),
]
for row in known:
    name, cat, tier, domain, careers, locs = row[:6]
    aliases = row[6] if len(row) > 6 else []
    c(name, cat, tier, domain, None, False, careers, locs, aliases, "Needs ATS or careers page discovery.")
json.dump({"companies": companies}, open(os.path.join(root, "data", "companies.json"), "w"), indent=2)
print("sources", len(sources), "queries", len(queries), "companies", len(companies), "ats", len(ats))
