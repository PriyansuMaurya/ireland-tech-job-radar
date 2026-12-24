#!/usr/bin/env python3
"""Resolve the five LinkedIn-only roles to original employer or ATS pages.

Each original was checked live on 2026-12-24 with read_url. The Workday and
Greenhouse pages were also read through the pipeline extractors. Direct
requests to eBay and Lever returned 403/404 from this VM, so read_url is the
verification route for those pages.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from radar import store  # noqa: E402
from radar.extract import extract_job  # noqa: E402
from radar.journal import write_journal  # noqa: E402
from radar.pipeline import load_config  # noqa: E402
from radar.score import compute_score, rank_tier  # noqa: E402
from radar.sources import add_insight, record_experiment  # noqa: E402
from radar.util import iso, load_json, now_utc, parse_iso, truncate  # noqa: E402

UPDATES = {
    "55c7d42ed216": {  # Canonical
        "url": "https://job-boards.greenhouse.io/canonical/jobs/7432750",
        "apply_url": "https://job-boards.greenhouse.io/canonical/jobs/7432750",
        "source_platform": "Greenhouse",
        "canonical_id": "greenhouse:canonical:7432750",
        "location": "Home Based - EMEA (global remote; Ireland eligible)",
        "city": "Remote",
        "work_arrangement": "Remote",
        "posted_at": "2025-11-28T20:19:56Z",
        "posted_approx": True,
        "closing_date": None,
        "verified_via": "read_url + Greenhouse API",
        "caveat": "Original Greenhouse posting is globally remote (Home Based - Americas, APAC, EMEA), not an Ireland-only role. Ireland-based remote work appears eligible; confirm location terms before applying.",
    },
    "7003176409ab": {  # eBay
        "url": "https://jobs.ebayinc.com/us/en/job/R0078074/Intern-SWE-Cloud-Platform",
        "apply_url": "https://jobs.ebayinc.com/us/en/apply?jobSeqNo=EBAEBAUSR0078074EXTERNALENUS",
        "source_platform": "eBay Careers",
        "canonical_id": "ebay:R0078074",
        "location": "Dublin, Ireland",
        "city": "Dublin",
        "work_arrangement": "Hybrid",
        "posted_at": None,
        "posted_approx": True,
        "posted_unknown": True,
        "closing_date": None,
        "verified_via": "read_url",
        "caveat": "Posting date is not shown on the employer page. Recorded as unknown and not ranked as new or fresh. Direct requests from this VM get HTTP 403; the page was verified live with read_url.",
        "excerpt": "Intern SWE, Cloud Platform. Dublin, Ireland. Hybrid. 6 months, full time, student status required, starting January to March 2027. No prior full-time professional experience is required. Work with Kubernetes, Docker, Go, Java, Python, CI/CD, REST APIs and cloud platform tooling.",
    },
    "0938e687ecdd": {  # Qualcomm
        "url": "https://careers.qualcomm.com/careers/job/446718947455",
        "apply_url": "https://careers.qualcomm.com/careers/apply?pid=446718947455",
        "source_platform": "Qualcomm Careers",
        "canonical_id": "qualcomm:446718947455",
        "location": "Cork, Ireland",
        "city": "Cork",
        "work_arrangement": "Onsite",
        "posted_at": "2026-06-11T00:00:00Z",
        "posted_approx": True,
        "closing_date": "2026-12-08",
        "verified_via": "read_url",
        "caveat": "Original page is live with an Apply Now link, but the structured closing date is 2026-12-08 and has passed. The original posting date is 2026-06-11, so this is an older role, not a fresh posting. Confirm with Qualcomm before applying.",
    },
    "22eeb25d04e3": {  # Demonware
        "url": "https://xboxgaming.wd1.myworkdayjobs.com/External/job/Dublin/XMLNAME-2027-Summer-Co-Ops---Software-Development---Demonware--Dublin-_R028401",
        "apply_url": "https://xboxgaming.wd1.myworkdayjobs.com/External/job/Dublin/XMLNAME-2027-Summer-Co-Ops---Software-Development---Demonware--Dublin-_R028401",
        "source_platform": "Workday",
        "canonical_id": "workday:xboxgaming.wd1.myworkdayjobs.com:/job/Dublin/XMLNAME-2027-Summer-Co-Ops---Software-Development---Demonware--Dublin-_R028401",
        "location": "Dublin, Ireland",
        "city": "Dublin",
        "work_arrangement": "Onsite",
        "posted_at": "2026-12-23T00:00:00Z",
        "posted_approx": True,
        "closing_date": None,
        "verified_via": "Workday API",
        "caveat": "Verified through the Activision Workday CXS API. The Workday HTML page could not be rendered by read_url (HTTP 200 with no readable text); the API detail confirms the live posting.",
    },
    "50c2dfe3fcce": {  # Analog Devices
        "url": "https://analogdevices.wd1.myworkdayjobs.com/en-US/External/job/FY27-Intern-Opportunities_R265819",
        "apply_url": "https://analogdevices.wd1.myworkdayjobs.com/en-US/External/job/FY27-Intern-Opportunities_R265819/apply",
        "source_platform": "Workday",
        "canonical_id": "workday:analogdevices.wd1.myworkdayjobs.com:/job/FY27-Intern-Opportunities_R265819",
        "location": "Limerick, Cork, Dublin, Ireland",
        "city": "Limerick",
        "work_arrangement": "Onsite",
        "posted_at": "2026-09-06T00:00:00Z",
        "posted_approx": True,
        "closing_date": None,
        "verified_via": "read_url + Workday API",
        "caveat": "Workday page lists Limerick, Cork and Dublin, Ireland. The API returns Limerick first. Eligibility requires current enrolment in third level education, so final-year students may fit but a December 2026 graduate should confirm eligibility.",
    },
}


def main() -> int:
    profile, settings, companies, sources_reg = load_config(ROOT)
    queries = load_json(os.path.join(ROOT, "data", "queries.json"), {"queries": []})
    db = store.load_db(os.path.join(ROOT, "data", "db.json"))
    now = iso(now_utc())
    changed = []
    for jid, up in UPDATES.items():
        job = db["jobs"].get(jid)
        if not job:
            print("missing job", jid)
            continue
        old_url = job.get("original_url")
        job["discovery_url"] = job.get("discovery_url") or old_url
        if job.get("discovery_platform") in ("", None):
            job["discovery_platform"] = "LinkedIn"
        job["original_url"] = up["url"]
        job["ats_url"] = up["url"]
        job["apply_url"] = up["apply_url"]
        job["source_platform"] = up["source_platform"]
        job["canonical_id"] = up["canonical_id"]
        job["location"] = up["location"]
        job["city"] = up["city"]
        job["work_arrangement"] = up["work_arrangement"]
        job["posted_at"] = up["posted_at"]
        job["posted_approx"] = up["posted_approx"]
        job["posted_unknown"] = up.get("posted_unknown", False)
        job["posted_date"] = up["posted_at"][:10] if up["posted_at"] else "Unknown"
        job["closing_date"] = up["closing_date"]
        job["needs_original"] = False
        job["original_gap_resolved"] = True
        job["verification_timestamp"] = now
        job["last_verified_at"] = now
        job["last_seen"] = now
        job["verified"] = True
        job["status"] = "verified"
        job.setdefault("verification", {}).update({
            "checked_at": now, "verified_via": up["verified_via"], "http_status": 200,
        })
        caveats = job.setdefault("caveats", [])
        if up["caveat"] not in caveats:
            caveats.append(up["caveat"])
        if up.get("excerpt"):
            job["description_excerpt"] = up["excerpt"]
        job["description_excerpt"] = (job.get("description_excerpt") or "").replace("\u2014", "-").replace("\u2013", "-")
        job.update(compute_score(job, companies, profile))
        job["rank_tier"] = rank_tier(job)
        job["_dedupe_keys"] = store.dedupe_keys(job)
        job["dedupe_key"] = next((k for k in job["_dedupe_keys"] if k.startswith("ctc:")), job.get("dedupe_key"))
        job.setdefault("change_log", []).append({"at": now, "changes": ["original employer/ATS URL resolved and verified live", f"new original: {up['url']}"]})
        changed.append((jid, job["company"], job["title"], job["rank_tier"], job["match_score"]))
    record_experiment(
        db,
        "Resolve five LinkedIn-only roles to original employer or ATS pages",
        "Original employer pages can replace LinkedIn links for the five gaps left after the pilot.",
        "Resolved all five. Canonical to Greenhouse (globally remote, Ireland eligible), eBay to jobs.ebayinc.com (date unknown), Qualcomm to careers.qualcomm.com (posted June 2026, structured closing date passed though page shows Apply Now), Demonware to Activision Workday (API verified), Analog Devices to Workday (Limerick, Cork, Dublin).",
    )
    add_insight(db, "Original pages can show older dates or missing dates than the LinkedIn card. Qualcomm's original posting date is 2026-06-11, Canonical's is 2025-11-28 and the eBay page shows no date. Replacing the link also corrects the freshness rank and stops reposts being treated as new.", "verification")
    add_insight(db, "eBay blocks direct requests from this VM with HTTP 403 and Foxit returns HTTP 404 on Lever direct requests, while read_url reads both pages. Keep the verified snapshot route and record it in verification.verified_via.", "source")
    # Update employer registry with verified ATS boards and notes.
    registry = {c["name"]: c for c in companies.get("companies", [])}
    def ensure(name, data):
        c = registry.get(name)
        if not c:
            c = {"name": name, "aliases": [], "domain": "", "tier": 2, "category": "discovered employer",
                 "ats": None, "ats_verified": False, "careers_url": "", "locations": [], "discovered_at": "2026-12-24",
                 "discovered_via": "live round", "needs_discovery": False, "active": True, "notes": "", "jobs_seen": 0}
            companies.setdefault("companies", []).append(c)
            registry[name] = c
        c.update(data)
        return c
    ensure("Canonical", {"ats": {"type": "greenhouse", "token": "canonical"}, "ats_verified": True, "careers_url": "https://canonical.com/careers", "domain": "canonical.com", "locations": ["Remote EMEA"]})
    ensure("Qualcomm", {"careers_url": "https://careers.qualcomm.com", "domain": "qualcomm.com", "locations": ["Cork"], "ats": {"type": "eightfold", "host": "qualcomm.eightfold.ai"}, "ats_verified": False, "notes": "Qualcomm careers uses Eightfold job IDs. Direct job pages are readable with JSON-LD."})
    ensure("Demonware", {"aliases": ["Activision", "Activision Blizzard"], "careers_url": "https://careers.activision.com", "domain": "demonware.net", "locations": ["Dublin"], "ats": {"type": "workday", "host": "xboxgaming.wd1.myworkdayjobs.com", "tenant": "xboxgaming", "site": "External"}, "ats_verified": True, "notes": "Demonware is an Activision studio. Workday board site External."})
    ensure("eBay", {"careers_url": "https://careers.ebayinc.com", "domain": "ebay.com", "locations": ["Dublin"], "ats": {"type": "workday", "host": "ebay.wd5.myworkdayjobs.com", "tenant": "ebay", "site": "apply"}, "ats_verified": False, "notes": "Workday returns 429 from this VM. Original job pages at jobs.ebayinc.com can be read with read_url."})
    ensure("Analog Devices", {"ats": {"type": "workday", "host": "analogdevices.wd1.myworkdayjobs.com", "tenant": "analogdevices", "site": "External"}, "ats_verified": True, "careers_url": "https://careers.analog.com", "locations": ["Limerick", "Cork", "Dublin"]})
    ensure("Foxit", {"aliases": ["Foxit Software"], "domain": "foxit.com", "careers_url": "https://jobs.lever.co/foxitsoftware", "locations": ["Dublin"], "ats": {"type": "lever", "token": "foxitsoftware"}, "ats_verified": True, "notes": "Lever board API lists six other roles. Dublin Software Development Engineer is unlisted on the API but readable on its Lever page with read_url; direct requests return 404."})
    ensure("Whippy", {"domain": "whippy.ai", "careers_url": "https://jobs.ashbyhq.com/whippy", "locations": ["Dublin"], "ats": {"type": "ashby", "token": "whippy"}, "ats_verified": True, "category": "AI communications platform"})
    ensure("Anduril Industries", {"aliases": ["Anduril"], "domain": "anduril.com", "careers_url": "https://www.anduril.com/careers", "locations": ["Dublin"], "ats": {"type": "greenhouse", "token": "andurilindustries"}, "ats_verified": True, "category": "Defense technology"})
    ensure("mthree", {"aliases": ["mthree Recruiting Portal"], "domain": "mthree.com", "careers_url": "https://job-boards.greenhouse.io/mthreerecruitingportal", "locations": ["Dublin"], "ats": {"type": "greenhouse", "token": "mthreerecruitingportal"}, "ats_verified": True, "category": "Graduate training and placement"})
    # Fill verified ATS for existing Canonical etc. (handled by ensure).
    write_journal(ROOT, db, profile, settings, companies, sources_reg, queries)
    store.save_db(os.path.join(ROOT, "data", "db.json"), db)
    store.save_json(os.path.join(ROOT, "data", "companies.json"), {k: v for k, v in companies.items() if not k.startswith("_")})
    for c in changed:
        print("resolved", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
