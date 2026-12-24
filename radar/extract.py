"""Fetch a posting and extract structured job data from ATS APIs, JSON-LD and HTML."""
from __future__ import annotations

import html
import json
import re
import urllib.parse

from .classify import extract_salary
from .util import (
    domain_of, extract_jsonld_blocks, http_fetch, http_json, html_to_text, iso,
    lower_norm, meta_content, norm_space, parse_iso, slug, truncate,
)

ATS_DOMAINS = [
    "greenhouse.io", "lever.co", "ashbyhq.com", "smartrecruiters.com", "myworkdayjobs.com",
    "workable.com", "teamtailor.com", "personio.de", "personio.com", "icims.com",
    "successfactors.com", "successfactors.eu", "oraclecloud.com", "recruitee.com", "tellent.com",
    "bamboohr.com", "jobvite.com", "pinpointhq.com", "breezy.hr", "rippling.com", "eightfold.ai",
    "ukg.com", "dayforcehcm.com", "taleo.net", "jazzhr.com", "zohorecruit.com", "adp.com",
    "bullhornstaffing.com", "applicantstack.com", "applicantpro.com", "comeet.com", "jobadder.com",
    "jobscore.com", "jobsoid.com", "manatal.com", "fountain.com", "freshteam.com",
    "cornerstoneondemand.com", "eploy.co.uk", "recruiterflow.com", "recruiti.co.uk",
    "talentlyft.com", "talentreef.com", "softgarden.io", "join.com", "gem.com", "catsone.com",
    "clayhr.com", "clockwork.email", "harbourats.com", "homerun.co",
]

PLATFORM_PATTERNS = [
    ("LinkedIn", r"linkedin\.com"), ("Indeed", r"(?:indeed\.[a-z.]+|ie\.indeed\.com)"),
    ("IrishJobs.ie", r"irishjobs\.ie"), ("Jobs.ie", r"jobs\.ie"), ("Glassdoor", r"glassdoor\."),
    ("JobsIreland", r"jobsireland\.ie"), ("GradIreland", r"gradireland\.com"),
    ("Prospects", r"prospects\.ac\.uk"), ("Jobbio", r"jobbio\.com"), ("IrishTalents", r"irishtalents\.com"),
    ("GetGot", r"getgot\.io"), ("Talent.com", r"talent\.com"), ("Jooble", r"jooble\.org"),
    ("Adzuna", r"adzuna\."), ("Google Jobs", r"google\.[a-z.]+/.*(?:jobs|search)"),
    ("Reddit", r"reddit\.com"), ("Hacker News", r"news\.ycombinator\.com"),
    ("Greenhouse", r"(?:boards|job-boards)\.greenhouse\.io|gh_jid="),
    ("Lever", r"jobs\.(?:eu\.)?lever\.co"), ("Ashby", r"jobs\.ashbyhq\.com"),
    ("SmartRecruiters", r"jobs\.smartrecruiters\.com|api\.smartrecruiters\.com"),
    ("Workday", r"myworkdayjobs\.com"), ("Workable", r"apply\.workable\.com"),
    ("Teamtailor", r"teamtailor\.com"), ("Personio", r"personio\."),
    ("ICIMS", r"icims\.com"), ("SuccessFactors", r"successfactors\."),
    ("Oracle Recruiting", r"oraclecloud\.com"), ("Recruitee", r"recruitee\.com"),
    ("BambooHR", r"bamboohr\.com"), ("Jobvite", r"jobvite\.com"), ("Pinpoint", r"pinpointhq\.com"),
    ("Breezy HR", r"breezy\.hr"), ("Rippling", r"rippling\.com"), ("JazzHR", r"jazzhr\.com"),
    ("Zoho Recruit", r"zohorecruit\.com"), ("Comeet", r"comeet\.com"), ("JobAdder", r"jobadder\.com"),
    ("Fountain", r"fountain\.com"), ("Freshteam", r"freshteam\.com"),
    ("Cornerstone", r"cornerstoneondemand\.com"), ("Eploy", r"eploy\.co\.uk"),
    ("JOIN", r"join\.com"), ("Gem", r"gem\.com"), ("CATS", r"catsone\.com"),
    ("Harbour ATS", r"harbourats\.com"), ("Homerun", r"homerun\.co"),
]

CLOSED_RE = re.compile(
    r"\b(?:no longer accepting applications?|this job (?:posting )?is no longer available|"
    r"position (?:has been )?filled|job has expired|posting has expired|applications? (?:are )?closed|"
    r"this job is no longer open|job not found|vacancy (?:is )?closed)\b",
    re.I,
)
AGGREGATOR_HOSTS = ("linkedin.", "indeed.", "glassdoor.", "irishjobs.", "jobs.ie", "google.", "talent.com", "jooble.", "adzuna.", "gradireland.", "jobbio.", "getgot.", "irishtalents.")


def detect_platform_from_url(url: str) -> str:
    low = (url or "").lower()
    for name, pat in PLATFORM_PATTERNS:
        if re.search(pat, low):
            return name
    return "Company career page"


def is_aggregator(url: str) -> bool:
    return any(h in (url or "").lower() for h in AGGREGATOR_HOSTS)


def _company_from_domain(domain: str) -> str:
    d = domain.replace("www.", "")
    if "myworkdayjobs" in d or "greenhouse" in d or "lever" in d or "ashbyhq" in d or "smartrecruiters" in d:
        return ""
    parts = d.split(".")
    if len(parts) >= 2:
        name = parts[-2] if parts[-1] not in ("ie", "co", "com") else parts[-3]
        return name.replace("-", " ").title()
    return ""


def _lookup_company_ats(url: str, companies_registry: dict | None, company_hint: str = "") -> dict | None:
    """Match URL or company name to a registered ATS config."""
    comps = (companies_registry or {}).get("companies", [])
    host = domain_of(url)
    for c in comps:
        ats = c.get("ats") or {}
        if not ats or not ats.get("type") or not c.get("ats_verified"):
            continue
        doms = [c.get("domain", "")] + list(c.get("domains", []))
        if any(d and (host == d or host.endswith("." + d)) for d in doms if d):
            return {"company": c, "ats": ats}
        if ats.get("type") == "greenhouse" and f"/{ats.get('token')}/" in url.lower():
            return {"company": c, "ats": ats}
        if ats.get("type") == "lever" and f"jobs.lever.co/{ats.get('token')}/" in url.lower():
            return {"company": c, "ats": ats}
        if ats.get("type") == "ashby" and f"jobs.ashbyhq.com/{ats.get('token')}/" in url.lower():
            return {"company": c, "ats": ats}
    if company_hint:
        ch = lower_norm(company_hint)
        for c in comps:
            names = [c.get("name", "")] + list(c.get("aliases", []))
            if any(lower_norm(n) == ch for n in names if n):
                ats = c.get("ats") or {}
                if ats.get("type") and c.get("ats_verified"):
                    return {"company": c, "ats": ats}
    return None


def _find_linkedin_apply_url(html_text: str) -> str | None:
    # Aggregator pages sometimes expose external apply links.
    for m in re.finditer(r'https?://[^"\'<>\s\\]+', html_text):
        u = html.unescape(m.group(0)).rstrip(").,;\"'")
        low = u.lower()
        if any(k in low for k in ("jobs.lever.co", "boards.greenhouse.io", "job-boards.greenhouse.io", "jobs.ashbyhq.com", "myworkdayjobs.com", "jobs.smartrecruiters.com", "apply.workable.com")) and "external" not in low:
            return u
    return None


def _parse_jsonld_job(html_text: str) -> dict | None:
    for block in extract_jsonld_blocks(html_text):
        if str(block.get("@type", "")).lower() in ("jobposting", "jobposting"):
            return block
        types = block.get("@type")
        if isinstance(types, list) and any(str(t).lower() == "jobposting" for t in types):
            return block
    return None


def _location_from_jsonld(job: dict) -> str:
    locs = job.get("jobLocation")
    if isinstance(locs, dict):
        locs = [locs]
    places = []
    for loc in locs or []:
        if not isinstance(loc, dict):
            continue
        addr = loc.get("address") if isinstance(loc.get("address"), dict) else loc
        if isinstance(addr, dict):
            parts = [addr.get("addressLocality"), addr.get("addressRegion"), addr.get("addressCountry")]
            parts = [str(p) for p in parts if p]
            if parts:
                places.append(", ".join(parts))
        elif isinstance(loc.get("name"), str):
            places.append(loc["name"])
    if not places and job.get("jobLocationType"):
        return "Remote"
    return "; ".join(dict.fromkeys(places))


def _jsonld_to_raw(job: dict, url: str, page_company: str = "") -> dict:
    title = html.unescape(norm_space(job.get("title", "")))
    org = job.get("hiringOrganization")
    company = ""
    if isinstance(org, dict):
        company = html.unescape(norm_space(org.get("name", "")))
    elif isinstance(org, str):
        company = html.unescape(norm_space(org))
    company = company or page_company
    desc_html = job.get("description", "") or ""
    desc = html_to_text(desc_html)
    location = _location_from_jsonld(job)
    if not location and job.get("jobLocationType"):
        location = "Remote"
    identifier = job.get("identifier")
    req_ids = []
    if isinstance(identifier, dict):
        val = identifier.get("value") or identifier.get("name")
        if val:
            req_ids.append(str(val))
    elif isinstance(identifier, str):
        req_ids.append(identifier)
    posted = job.get("datePosted")
    valid = job.get("validThrough")
    emp = job.get("employmentType", "")
    if isinstance(emp, list):
        emp = ", ".join(str(x) for x in emp)
    return {
        "company": company, "title": title, "location": location, "description": desc,
        "description_html": desc_html, "posted_at": posted, "closing_date": valid,
        "employment_type": norm_space(str(emp)), "salary": extract_salary(desc),
        "original_url": url, "apply_url": url, "req_ids": [r for r in req_ids if r],
        "job_location_type": job.get("jobLocationType", ""), "raw_meta": {"source": "jsonld"},
    }


def _fetch_greenhouse(token: str, job_id: str) -> dict:
    r = http_json(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs/{job_id}")
    if not r["ok"]:
        return {"ok": False, "error": f"Greenhouse API {r['status']} {r['error']}".strip(), "http_status": r["status"]}
    try:
        j = json.loads(r["text"])
    except Exception as e:
        return {"ok": False, "error": f"Greenhouse JSON parse: {e}", "http_status": r["status"]}
    desc = html_to_text(j.get("content", ""))
    loc = ""
    if isinstance(j.get("location"), dict):
        loc = j["location"].get("name", "") or ""
    ats_url = f"https://job-boards.greenhouse.io/{token}/jobs/{job_id}"
    original = j.get("absolute_url") or ats_url
    req_ids = [str(j.get("requisition_id"))] if j.get("requisition_id") else []
    req_ids += re.findall(r"\bR-\d{3,}\b", j.get("title", "") + " " + desc[:12000])
    posted = j.get("first_published") or j.get("updated_at")
    approx = not bool(j.get("first_published"))
    return {
        "ok": True, "company": "", "title": norm_space(j.get("title", "")), "location": loc,
        "description": desc, "description_html": j.get("content", ""), "posted_at": posted,
        "posted_approx": approx, "closing_date": j.get("application_deadline") or None,
        "employment_type": "", "salary": extract_salary(desc), "original_url": original,
        "apply_url": original, "ats_url": ats_url, "canonical_id": f"greenhouse:{token}:{job_id}",
        "req_ids": list(dict.fromkeys(req_ids)), "raw_meta": {"source": "greenhouse", "updated_at": j.get("updated_at"), "first_published": j.get("first_published")},
        "fetch_url": f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs/{job_id}",
        "http_status": 200,
    }


def _fetch_lever(token: str, posting_id: str) -> dict:
    r = http_json(f"https://api.lever.co/v0/postings/{token}/{posting_id}")
    if not r["ok"]:
        r2 = http_json(f"https://api.lever.co/v0/postings/{token}?mode=json")
        if r2["ok"]:
            try:
                for j in json.loads(r2["text"]):
                    if str(j.get("id")) == str(posting_id):
                        return _lever_obj_to_raw(j, token)
            except Exception:
                pass
        return {"ok": False, "error": f"Lever API {r['status']} {r['error']}".strip(), "http_status": r["status"]}
    try:
        j = json.loads(r["text"])
    except Exception as e:
        return {"ok": False, "error": f"Lever JSON parse: {e}", "http_status": r["status"]}
    return _lever_obj_to_raw(j, token)


def _lever_obj_to_raw(j: dict, token: str) -> dict:
    cats = j.get("categories") or {}
    desc_parts = [j.get("descriptionPlain") or html_to_text(j.get("description", "")), j.get("additionalPlain") or html_to_text(j.get("additional", ""))]
    for lst in j.get("lists") or []:
        desc_parts.append(lst.get("text", ""))
        desc_parts.append(html_to_text(lst.get("content", "")))
    desc = "\n\n".join(p for p in desc_parts if p)
    created = j.get("createdAt")
    posted = None
    if isinstance(created, (int, float)):
        import datetime as dt
        posted = dt.datetime.fromtimestamp(created / 1000.0, tz=dt.timezone.utc).isoformat().replace("+00:00", "Z")
    req_ids = re.findall(r"\bR-\d{3,}\b", j.get("text", "") + " " + desc[:12000])
    return {
        "ok": True, "company": "", "title": norm_space(j.get("text", "")),
        "location": norm_space(cats.get("location", "") or ""), "description": desc,
        "description_html": j.get("description", ""), "posted_at": posted, "posted_approx": False,
        "closing_date": None, "employment_type": norm_space(str(cats.get("commitment", "") or "")),
        "salary": extract_salary(desc), "original_url": j.get("hostedUrl") or f"https://jobs.lever.co/{token}/{j.get('id')}",
        "apply_url": j.get("applyUrl") or j.get("hostedUrl") or "",
        "ats_url": j.get("hostedUrl") or "", "canonical_id": f"lever:{token}:{j.get('id')}",
        "req_ids": list(dict.fromkeys(req_ids)), "raw_meta": {"source": "lever", "workplaceType": j.get("workplaceType"), "team": cats.get("team")},
        "fetch_url": f"https://api.lever.co/v0/postings/{token}/{j.get('id')}", "http_status": 200,
    }


def _fetch_ashby(token: str, job_id: str, url: str) -> dict:
    r = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{token}")
    if not r["ok"]:
        return {"ok": False, "error": f"Ashby API {r['status']} {r['error']}".strip(), "http_status": r["status"]}
    try:
        jobs = json.loads(r["text"]).get("jobs", [])
    except Exception as e:
        return {"ok": False, "error": f"Ashby JSON parse: {e}", "http_status": r["status"]}
    j = next((x for x in jobs if str(x.get("id")) == str(job_id) or (x.get("jobUrl") and job_id in x.get("jobUrl"))), None)
    if not j:
        return {"ok": False, "error": "Ashby job not found on board", "http_status": 404}
    desc = html_to_text(j.get("descriptionHtml", "") or j.get("descriptionPlain", ""))
    return {
        "ok": True, "company": "", "title": norm_space(j.get("title", "")),
        "location": norm_space(j.get("location", "") or ""), "description": desc,
        "description_html": j.get("descriptionHtml", ""), "posted_at": j.get("publishedAt"),
        "posted_approx": not bool(j.get("publishedAt")), "closing_date": None,
        "employment_type": norm_space(str(j.get("employmentType", "") or "")),
        "salary": extract_salary(desc), "original_url": j.get("jobUrl") or url,
        "apply_url": j.get("applyUrl") or j.get("jobUrl") or url, "ats_url": j.get("jobUrl") or url,
        "canonical_id": f"ashby:{token}:{j.get('id')}", "req_ids": [],
        "raw_meta": {"source": "ashby", "workplaceType": j.get("workplaceType")},
        "fetch_url": f"https://api.ashbyhq.com/posting-api/job-board/{token}", "http_status": 200,
    }


def _fetch_smartrecruiters(company: str, posting_id: str, url: str) -> dict:
    r = http_json(f"https://api.smartrecruiters.com/v1/companies/{company}/postings/{posting_id}")
    if not r["ok"]:
        return {"ok": False, "error": f"SmartRecruiters API {r['status']} {r['error']}".strip(), "http_status": r["status"]}
    try:
        j = json.loads(r["text"])
    except Exception as e:
        return {"ok": False, "error": f"SmartRecruiters JSON parse: {e}", "http_status": r["status"]}
    sections = ((j.get("jobAd") or {}).get("sections") or {})
    parts = []
    for key in ("companyDescription", "jobDescription", "qualifications", "additionalInformation"):
        sec = sections.get(key)
        if isinstance(sec, dict):
            parts.append(html_to_text(sec.get("text", "")))
    desc = "\n\n".join(p for p in parts if p)
    loc = j.get("location") or {}
    loc_s = ", ".join(x for x in [loc.get("city"), loc.get("region"), loc.get("country")] if x)
    return {
        "ok": True, "company": norm_space(j.get("company", {}).get("name", "") if isinstance(j.get("company"), dict) else ""),
        "title": norm_space(j.get("name", "")), "location": loc_s, "description": desc,
        "description_html": "", "posted_at": j.get("releasedDate"), "posted_approx": False,
        "closing_date": j.get("expirationDate"), "employment_type": norm_space(str((j.get("typeOfEmployment") or {}).get("label", "") if isinstance(j.get("typeOfEmployment"), dict) else j.get("typeOfEmployment", "") or "")),
        "salary": extract_salary(desc), "original_url": url, "apply_url": j.get("applyUrl") or url,
        "ats_url": url, "canonical_id": f"smartrecruiters:{company}:{posting_id}", "req_ids": [],
        "raw_meta": {"source": "smartrecruiters", "ref": j.get("ref")},
        "fetch_url": f"https://api.smartrecruiters.com/v1/companies/{company}/postings/{posting_id}", "http_status": 200,
    }


def _fetch_workday(url: str) -> dict:
    """Workday job pages. Uses JSON-LD first, then the CXS job detail API."""
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc
    parts = [p for p in parsed.path.split("/") if p]
    tenant = host.split(".")[0]
    locale_re = re.compile(r"^[a-z]{2}(?:-[A-Z]{2})?$")
    if parts and locale_re.match(parts[0]):
        parts = parts[1:]
    if not parts:
        return {"ok": False, "error": "Workday URL missing site", "http_status": 400}
    site = parts[0]
    external_path = "/" + "/".join(parts[1:])
    # Try JSON-LD on the HTML page.
    page = http_fetch(url)
    if page["ok"] and page["text"]:
        job = _parse_jsonld_job(page["text"])
        if job:
            raw = _jsonld_to_raw(job, url)
            raw.update({"ok": True, "posted_approx": not bool(raw.get("posted_at")), "canonical_id": f"workday:{host}:{external_path}",
                        "ats_url": url, "fetch_url": url, "http_status": page["status"], "raw_meta": {"source": "workday-jsonld"}})
            raw["req_ids"] = re.findall(r"\b(?:R-?\d{3,}|JR\d{4,}|REQ-?\d+)\b", raw.get("title", "") + " " + external_path)
            return raw
    r = http_json(f"https://{host}/wday/cxs/{tenant}/{site}{external_path}")
    if not r["ok"]:
        return {"ok": False, "error": f"Workday fetch failed (HTML {page.get('status')}, API {r['status']})", "http_status": r["status"]}
    try:
        j = json.loads(r["text"]).get("jobPostingInfo", {})
    except Exception as e:
        return {"ok": False, "error": f"Workday JSON parse: {e}", "http_status": r["status"]}
    if not j:
        return {"ok": False, "error": "Workday job detail empty", "http_status": 404}
    desc = html_to_text(j.get("jobDescription", ""))
    req_ids = re.findall(r"\b(?:R-?\d{3,}|JR\d{4,}|REQ-?\d+)\b", j.get("title", "") + " " + external_path)
    return {
        "ok": True, "company": "", "title": norm_space(j.get("title", "")),
        "location": norm_space(j.get("location", "") or ""), "description": desc,
        "description_html": j.get("jobDescription", ""), "posted_at": j.get("startDate") or j.get("postedOn"),
        "posted_approx": not bool(j.get("startDate")), "closing_date": j.get("endDate"),
        "employment_type": norm_space(str(j.get("timeType", "") or "")), "salary": extract_salary(desc),
        "original_url": url, "apply_url": j.get("externalUrl") or url, "ats_url": url,
        "canonical_id": f"workday:{host}:{external_path}", "req_ids": list(dict.fromkeys(req_ids)),
        "raw_meta": {"source": "workday-api"}, "fetch_url": f"https://{host}/wday/cxs/{tenant}/{site}{external_path}",
        "http_status": 200,
    }


def detect_ats(url: str, companies_registry: dict | None = None, company_hint: str = "") -> dict | None:
    low = (url or "").lower()
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    qs = urllib.parse.parse_qs(parsed.query)
    # Greenhouse
    m = re.search(r"greenhouse\.io/(?:embed/job_app\?for=)?([a-z0-9_\-]+)(?:/jobs/|/)?(\d+)", low)
    gh_id = qs.get("gh_jid", [None])[0]
    if gh_id:
        token = None
        m2 = re.search(r"(?:boards|job-boards)\.greenhouse\.io/([a-z0-9_\-]+)", low)
        if m2:
            token = m2.group(1)
        if not token:
            reg = _lookup_company_ats(url, companies_registry, company_hint)
            if reg and reg["ats"].get("type") == "greenhouse":
                token = reg["ats"].get("token")
        if not token:
            # Common company domains that embed Greenhouse (canonical registry is preferred).
            domain_map = {"stripe.com": "stripe", "pinterestcareers.com": "pinterest", "mongodb.com": "mongodb"}
            token = domain_map.get(domain_of(url))
        if token:
            return {"type": "greenhouse", "token": token, "job_id": gh_id}
    if m:
        return {"type": "greenhouse", "token": m.group(1), "job_id": m.group(2)}
    # Lever
    m = re.search(r"lever\.co/([a-z0-9_\-]+)/([a-f0-9\-]{8,})", low)
    if m:
        return {"type": "lever", "token": m.group(1), "job_id": m.group(2)}
    # Ashby
    m = re.search(r"ashbyhq\.com/([a-z0-9_\-]+)/([a-f0-9\-]{8,})", low)
    if m:
        return {"type": "ashby", "token": m.group(1), "job_id": m.group(2)}
    # SmartRecruiters
    m = re.search(r"smartrecruiters\.com/([a-zA-Z0-9_\-]+)/(\d{6,})", low)
    if m:
        return {"type": "smartrecruiters", "token": m.group(1), "job_id": m.group(2)}
    # Workday
    if "myworkdayjobs.com" in host:
        return {"type": "workday", "url": url}
    return None


def fetch_original_from_company_board(company: str, req_ids: list[str], title: str, companies_registry: dict | None) -> tuple[str, dict] | None:
    """If a known employer has a verified ATS board, find the original posting by requisition id or exact title."""
    if not companies_registry:
        return None
    comp = lower_norm(company)
    matches = []
    for c in companies_registry.get("companies", []):
        names = [c.get("name", "")] + list(c.get("aliases", []))
        if any(lower_norm(n) == comp for n in names if n) and c.get("ats_verified"):
            matches.append(c)
    if not matches:
        return None
    c = matches[0]
    ats = c.get("ats") or {}
    atype = ats.get("type")
    ids = [str(x).strip() for x in req_ids if x]
    try:
        if atype == "greenhouse":
            r = http_json(f"https://boards-api.greenhouse.io/v1/boards/{ats['token']}/jobs")
            if not r["ok"]:
                return None
            for j in json.loads(r["text"]).get("jobs", []):
                blob = f"{j.get('title','')} {j.get('id','')}"
                if (ids and any(i in blob for i in ids)) or lower_norm(j.get("title")) == lower_norm(title):
                    url = j.get("absolute_url") or f"https://job-boards.greenhouse.io/{ats['token']}/jobs/{j['id']}"
                    return url, {"type": "greenhouse", "token": ats["token"], "job_id": str(j["id"])}
        elif atype == "lever":
            r = http_json(f"https://api.lever.co/v0/postings/{ats['token']}?mode=json")
            if not r["ok"]:
                return None
            for j in json.loads(r["text"]):
                blob = f"{j.get('text','')} {j.get('id','')}"
                if (ids and any(i in blob for i in ids)) or lower_norm(j.get("text")) == lower_norm(title):
                    return j.get("hostedUrl"), {"type": "lever", "token": ats["token"], "job_id": str(j["id"])}
        elif atype == "ashby":
            r = http_json(f"https://api.ashbyhq.com/posting-api/job-board/{ats['token']}")
            if not r["ok"]:
                return None
            for j in json.loads(r["text"]).get("jobs", []):
                blob = f"{j.get('title','')} {j.get('id','')}"
                if (ids and any(i in blob for i in ids)) or lower_norm(j.get("title")) == lower_norm(title):
                    return j.get("jobUrl"), {"type": "ashby", "token": ats["token"], "job_id": str(j["id"])}
    except Exception:
        return None
    return None


def _fetch_generic(url: str) -> dict:
    page = http_fetch(url)
    if not page["ok"]:
        return {"ok": False, "error": f"Fetch failed: {page['error'] or page['status']}", "http_status": page["status"]}
    text = page["text"]
    job = _parse_jsonld_job(text)
    meta_title = meta_content(text, "og:title", "twitter:title")
    site_name = meta_content(text, "og:site_name")
    page_title = meta_title or meta_content(text, "title")
    if job:
        raw = _jsonld_to_raw(job, url, page_company=site_name)
        raw.update({"ok": True, "posted_approx": not bool(raw.get("posted_at")), "fetch_url": url,
                    "http_status": page["status"], "final_url": page["final_url"],
                    "page_title": page_title, "meta_site_name": site_name,
                    "canonical_id": None, "ats_url": url})
        raw["req_ids"] = list(dict.fromkeys(raw.get("req_ids", []) + re.findall(r"\b(?:R-?\d{4,}|JR\d{5,}|REQ-?\d{4,})\b", raw.get("title", "") + " " + raw.get("description", "")[:4000])))
        return raw
    # No JSON-LD: use visible text plus meta.
    visible = html_to_text(text)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S | re.I)
    title = norm_space(html_to_text(h1.group(1))) if h1 else page_title
    return {
        "ok": True, "company": site_name, "title": title, "location": "",
        "description": visible[:30000], "description_html": "", "posted_at": None, "posted_approx": True,
        "closing_date": None, "employment_type": "", "salary": extract_salary(visible),
        "original_url": url, "apply_url": url, "ats_url": url, "canonical_id": None,
        "req_ids": [], "raw_meta": {"source": "html-fallback"}, "fetch_url": url,
        "http_status": page["status"], "final_url": page["final_url"], "page_title": page_title,
        "meta_site_name": site_name, "closed_signal": bool(CLOSED_RE.search(visible)),
    }


def extract_job(url: str, hints: dict | None = None, companies_registry: dict | None = None) -> dict:
    """Resolve and fetch a job posting. Tries the original employer/ATS page when known."""
    hints = hints or {}
    url = (url or "").strip()
    if not url:
        return {"ok": False, "error": "Missing URL", "http_status": 0}
    platform_hint = detect_platform_from_url(url)
    company_hint = hints.get("company", "")
    title_hint = hints.get("title", "")
    discovery_url = hints.get("discovery_url") or url

    # Aggregator: try known ATS by company first, or external apply link on the page.
    if is_aggregator(url):
        page = None
        if platform_hint == "LinkedIn":
            page = http_fetch(url)
            if page["ok"]:
                job = _parse_jsonld_job(page["text"])
                raw_li = None
                if job:
                    raw_li = _jsonld_to_raw(job, url, page_company=meta_content(page["text"], "og:site_name"))
                    raw_li.update({"ok": True, "posted_approx": not bool(raw_li.get("posted_at")), "fetch_url": url,
                                   "http_status": page["status"], "ats_url": url, "canonical_id": None,
                                   "closed_signal": bool(CLOSED_RE.search(raw_li.get("description", ""))) or bool(re.search(r"no longer accepting applications", page["text"], re.I))})
                else:
                    raw_li = {"ok": True, "company": company_hint or meta_content(page["text"], "og:site_name"),
                              "title": title_hint or meta_content(page["text"], "og:title"),
                              "location": hints.get("location", ""), "description": html_to_text(page["text"])[:30000],
                              "posted_at": None, "posted_approx": True, "original_url": url, "apply_url": url,
                              "fetch_url": url, "ats_url": url, "canonical_id": None, "req_ids": [],
                              "http_status": page["status"], "raw_meta": {"source": "linkedin-html"},
                              "closed_signal": bool(re.search(r"no longer accepting applications", page["text"], re.I))}
                comp = raw_li.get("company") or company_hint
                req_ids = raw_li.get("req_ids", [])
                # Best effort original resolution from the employer's known ATS board.
                found = fetch_original_from_company_board(comp, req_ids, raw_li.get("title", ""), companies_registry) if comp else None
                if not found and req_ids and companies_registry:
                    # identifier name may be the company; try hint company too.
                    found = fetch_original_from_company_board(company_hint or comp, req_ids, raw_li.get("title", ""), companies_registry)
                if found:
                    orig_url, ats = found
                    raw_orig = _resolve_known_ats(orig_url, ats)
                    if raw_orig.get("ok"):
                        raw_orig["discovery_url"] = discovery_url
                        raw_orig["discovery_platform"] = platform_hint
                        raw_orig["resolved_from"] = url
                        raw_orig["company_hint"] = comp
                        raw_orig["company"] = raw_orig.get("company") or comp or company_hint
                        return raw_orig
                # Try an external apply link if one is clearly present.
                ext = _find_linkedin_apply_url(page["text"])
                if ext and ext.rstrip("/") != url.rstrip("/"):
                    raw_ext = extract_job(ext, {"company": comp, "title": raw_li.get("title"), "location": raw_li.get("location")}, companies_registry)
                    if raw_ext.get("ok") and raw_ext.get("canonical_id"):
                        raw_ext["discovery_url"] = discovery_url
                        raw_ext["discovery_platform"] = platform_hint
                        raw_ext["resolved_from"] = url
                        raw_ext["company_hint"] = comp
                        raw_ext["company"] = raw_ext.get("company") or comp or company_hint
                        return raw_ext
                raw_li["discovery_url"] = discovery_url
                raw_li["discovery_platform"] = platform_hint
                raw_li["source_platform"] = platform_hint
                raw_li["company_hint"] = company_hint or comp
                raw_li["title_hint"] = title_hint
                raw_li["location_hint"] = hints.get("location", "")
                return raw_li
            return {"ok": False, "error": f"Fetch failed: {page['error'] or page['status']}", "http_status": page["status"], "source_platform": platform_hint}
        # Other aggregators: generic fetch then look for ATS links.
        page = http_fetch(url)
        if not page["ok"]:
            return {"ok": False, "error": f"Fetch failed: {page['error'] or page['status']}", "http_status": page["status"], "source_platform": platform_hint}
        ext = _find_linkedin_apply_url(page["text"])
        if ext and ext.rstrip("/") != url.rstrip("/"):
            raw_ext = extract_job(ext, hints, companies_registry)
            if raw_ext.get("ok") and raw_ext.get("canonical_id"):
                raw_ext["discovery_url"] = discovery_url
                raw_ext["discovery_platform"] = platform_hint
                raw_ext["resolved_from"] = url
                return raw_ext
        job = _parse_jsonld_job(page["text"])
        if job:
            raw = _jsonld_to_raw(job, url, page_company=meta_content(page["text"], "og:site_name"))
            raw.update({"ok": True, "posted_approx": not bool(raw.get("posted_at")), "fetch_url": url,
                        "http_status": page["status"], "canonical_id": None, "ats_url": url,
                        "discovery_url": discovery_url, "discovery_platform": platform_hint,
                        "source_platform": platform_hint, "company_hint": company_hint or raw.get("company"),
                        "title_hint": title_hint, "location_hint": hints.get("location", ""),
                        "closed_signal": bool(CLOSED_RE.search(page["text"]))})
            return raw
        return {"ok": False, "error": f"{platform_hint} page has no structured job data; submit the original employer/ATS URL", "http_status": page["status"], "source_platform": platform_hint}

    # Direct ATS or company page.
    ats = detect_ats(url, companies_registry, company_hint)
    raw = _resolve_known_ats(url, ats) if ats else None
    if raw:
        if raw.get("ok"):
            raw["discovery_url"] = hints.get("discovery_url") or url
            raw["discovery_platform"] = hints.get("source_platform") or platform_hint
            raw["company_hint"] = company_hint
            raw["title_hint"] = title_hint
            raw["location_hint"] = hints.get("location", "")
            if not raw.get("company"):
                reg = _lookup_company_ats(url, companies_registry, company_hint)
                if reg:
                    raw["company"] = reg["company"].get("name", "")
        return raw
    raw = _fetch_generic(url)
    if raw.get("ok"):
        raw["discovery_url"] = hints.get("discovery_url") or url
        raw["discovery_platform"] = hints.get("source_platform") or platform_hint
        raw["source_platform"] = platform_hint
        raw["company_hint"] = company_hint
        raw["title_hint"] = title_hint
        raw["location_hint"] = hints.get("location", "")
    return raw


def _resolve_known_ats(url: str, ats: dict) -> dict:
    atype = ats.get("type")
    if atype == "greenhouse":
        return _fetch_greenhouse(ats["token"], ats["job_id"])
    if atype == "lever":
        return _fetch_lever(ats["token"], ats["job_id"])
    if atype == "ashby":
        return _fetch_ashby(ats["token"], ats["job_id"], url)
    if atype == "smartrecruiters":
        return _fetch_smartrecruiters(ats["token"], ats["job_id"], url)
    if atype == "workday":
        return _fetch_workday(url)
    return {"ok": False, "error": "Unknown ATS type", "http_status": 0}
