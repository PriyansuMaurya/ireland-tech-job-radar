#!/usr/bin/env python3
"""Submit the Foxit role from the read_url snapshot.

The Lever posting page is readable by read_url and was checked live, but the
Lever board API and direct requests return 404 for this unlisted posting from
this VM. The snapshot below is the verified read_url text. No date was shown,
so posted_at stays None and the role is never ranked as new or fresh.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from radar import store  # noqa: E402
from radar.journal import git_commit, write_journal  # noqa: E402
from radar.pipeline import load_config, process_candidate  # noqa: E402
from radar.util import iso, load_json, now_utc  # noqa: E402

URL = "https://jobs.lever.co/foxitsoftware/e47b16ac-9552-4fe3-8a49-cb52cfe9ddbc"
DESCRIPTION = """Software Development Engineer
Dublin
EMEA R&D - International Engineering Center / Full-time / Hybrid
Junior Software Engineer (AI & Document Systems)
Location: Ireland (Hybrid - Dublin area)
Type: Full-time
About the role
Foxit is hiring a Junior Software Engineer to join our Ireland-based team building AI-powered, document-centric applications. This role is a strong fit for a recent graduate or early-career engineer with solid Python fundamentals and genuine curiosity about LLMs and document systems.
You'll learn by doing, working alongside senior engineers to build and improve software that processes, manages, and analyses documents (especially PDFs) using modern AI techniques.
What you'll do
Develop and maintain Python-based applications and services
Support delivery of AI-powered features using LLMs in document workflows
Assist with prompting and context management for document-focused use cases
Contribute to document ingestion and management workflows
Help process and extract information from PDF documents (text + structure basics)
Work with embeddings and introductory semantic search concepts
Write clean, tested, and well-documented code
Collaborate via code reviews, team discussions, and iterative delivery
Take direction from team leads and grow your skills through mentorship
What you'll bring (required)
Bachelor's degree in Computer Science / Software Engineering (or related)
Strong Python skills and good software fundamentals
Foundational understanding of AI and LLM concepts
Exposure to prompting and LLM-driven workflows (coursework, projects, internship, etc.)
Basic knowledge of document management concepts
Familiarity with PDF structure and text extraction concepts
Strong problem-solving mindset and willingness to learn quickly
Nice to have (bonus)
Introductory experience with RAG concepts
Familiarity with embeddings and/or vector databases
Exposure to vLLM, Ollama, or similar tooling
Basic understanding of REST APIs
Awareness of data privacy and GDPR principles
What success looks like
You ramp quickly on our codebase and ship reliable improvements
You collaborate well (communication, reviews, asking good questions)
You build confidence in LLM/document workflows while strengthening engineering fundamentals
"""


def main() -> int:
    profile, settings, companies, sources_reg = load_config(ROOT)
    queries = load_json(os.path.join(ROOT, "data", "queries.json"), {"queries": []})
    db = store.load_db(os.path.join(ROOT, "data", "db.json"))
    cand = {
        "url": URL, "company": "Foxit", "title": "Software Development Engineer",
        "location": "Dublin, Ireland", "source": "lever", "source_id": "lever",
        "source_platform": "Lever", "arm": "A", "query_id": "exp-004-arm-a",
        "caveats": [
            "Posting date is not shown on the Lever page. Recorded as unknown and not ranked as new or fresh.",
            "Direct requests from this VM get HTTP 404 from Lever and the board API does not list this posting. Verified live with read_url on the employer Lever page.",
        ],
    }
    raw = {
        "ok": True, "company": "Foxit", "title": "Software Development Engineer",
        "location": "Dublin, Ireland", "description": DESCRIPTION, "description_html": "",
        "posted_at": None, "posted_approx": True, "closing_date": None,
        "employment_type": "Full-time", "salary": "Not stated",
        "original_url": URL, "apply_url": URL + "/apply", "ats_url": URL,
        "canonical_id": "lever:foxitsoftware:e47b16ac-9552-4fe3-8a49-cb52cfe9ddbc",
        "req_ids": [], "raw_meta": {"source": "read_url", "workplaceType": "Hybrid"},
        "fetch_url": URL, "http_status": 200, "discovery_url": URL, "discovery_platform": "Lever",
        "source_platform": "Lever", "company_hint": "Foxit", "title_hint": "Software Development Engineer",
        "location_hint": "Dublin, Ireland", "resolved_from": None,
    }
    outcome = process_candidate(db, cand, ROOT, profile, companies, settings, raw_override=raw)
    # Keep an explicit record of the verification route.
    jid = outcome.get("job_id")
    if jid and jid in db.get("jobs", {}):
        rec = db["jobs"][jid]
        rec.setdefault("verification", {})["checked_at"] = iso(now_utc())
        rec["verification"]["verified_via"] = "read_url"
        rec["verification"]["http_status"] = 200
    run = {
        "id": "run-" + now_utc().strftime("%Y%m%d%H%M%S") + "-submit",
        "type": "submit-batch", "started_at": iso(), "finished_at": iso(), "queries": ["exp-004-arm-a"],
        "found": 1, "valid": 1 if outcome.get("outcome") in ("new_verified", "duplicate", "updated") else 0,
        "new": 1 if outcome.get("outcome") == "new_verified" else 0,
        "duplicates": 1 if outcome.get("outcome") == "duplicate" else 0,
        "rejected": 1 if outcome.get("outcome") == "rejected" else 0, "unverified": 0,
        "errors": [], "outcomes": [{"input": cand, "outcome": outcome.get("outcome"), "job_id": jid, "reasons": outcome.get("reasons", [])}],
        "source_ids": ["lever"], "arm": "A",
    }
    db["runs"].append(run)
    db["meta"]["last_cycle_at"] = iso()
    db["meta"]["cycles"] = int(db["meta"].get("cycles", 0)) + 1
    write_journal(ROOT, db, profile, settings, companies, sources_reg, queries)
    store.save_db(os.path.join(ROOT, "data", "db.json"), db)
    print("Foxit outcome:", outcome.get("outcome"), outcome.get("reasons"), "job", jid)
    if outcome.get("record"):
        r = outcome["record"]
        print(" ", r.get("company"), "|", r.get("title"), "|", r.get("posted_at"), "unknown", r.get("posted_unknown"), "| tier", r.get("rank_tier"), "| score", r.get("match_score"), "| exp", r.get("experience_requirement"), r.get("entry_level"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
