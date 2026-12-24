#!/usr/bin/env python3
"""Ireland tech job radar CLI.

Commands:
  submit       submit one candidate or a JSON file of candidates
  sweep        run registered LinkedIn guest queries
  watch        recheck verified employer ATS boards
  report       list new verified jobs, newest first, with all fields
  scoreboard   query and source performance scoreboard
  tune         apply learning-loop rules to query and source registries
  journal      regenerate all journal files
  verify       re-verify one stored job and mark it expired if closed
  import-seed  import an existing seen-jobs database for dedupe
  status       short status summary
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from radar import store  # noqa: E402
from radar.extract import detect_platform_from_url, extract_job  # noqa: E402
from radar.journal import git_commit, write_journal  # noqa: E402
from radar.pipeline import load_config, process_candidate  # noqa: E402
from radar.report import print_report, public_record  # noqa: E402
from radar.score import is_strong_alert, rank_tier  # noqa: E402
from radar.sources import sweep_linkedin, watch_companies, tune, record_experiment, add_insight  # noqa: E402
from radar.util import iso, load_json, now_utc, save_json  # noqa: E402


def _paths(root: str) -> dict:
    return {
        "db": os.path.join(root, "data", "db.json"),
        "queries": os.path.join(root, "data", "queries.json"),
        "sources": os.path.join(root, "data", "sources.json"),
        "companies": os.path.join(root, "data", "companies.json"),
    }


def _context(root: str):
    profile, settings, companies, sources_reg = load_config(root)
    queries = load_json(_paths(root)["queries"], {"queries": []}) or {"queries": []}
    queries["_path"] = _paths(root)["queries"]
    sources_reg["_path"] = _paths(root)["sources"]
    return profile, settings, companies, sources_reg, queries


def _save_all(root: str, db: dict, companies: dict, queries: dict, sources_reg: dict):
    store.save_db(_paths(root)["db"], db)
    if companies.get("_path"):
        save_json(companies["_path"], {k: v for k, v in companies.items() if not k.startswith("_")})
    if queries.get("_path"):
        save_json(queries["_path"], {"queries": queries.get("queries", [])})


def _source_id_from_input(src: str | None, url: str) -> tuple[str, str]:
    """Return (source_id, source_platform)."""
    s = (src or "").strip().lower()
    if s in ("linkedin", "linkedin-guest", "linkedin jobs"):
        return "linkedin-guest", "LinkedIn"
    if s in ("greenhouse", "lever", "ashby", "smartrecruiters", "workday"):
        return s, s.title()
    if s:
        return s.replace(" ", "-"), src
    plat = detect_platform_from_url(url)
    sid = {"LinkedIn": "linkedin-guest", "Greenhouse": "greenhouse", "Lever": "lever", "Ashby": "ashby",
           "SmartRecruiters": "smartrecruiters", "Workday": "workday"}.get(plat, plat.lower().replace(" ", "-"))
    return sid, plat


def _query_arm(queries: dict, query_id: str | None) -> str:
    if not query_id:
        return ""
    for q in queries.get("queries", []):
        if q.get("id") == query_id:
            return str(q.get("arm") or "")
    return ""


def _normalize_cli_candidate(args, queries: dict | None = None) -> dict:
    url = (args.url or "").strip()
    src = args.source or ""
    sid, plat = _source_id_from_input(src, url)
    cand = {
        "url": url, "company": args.company or "", "title": args.title or "", "location": args.location or "",
        "source": src, "source_id": sid, "source_platform": args.source_platform or plat,
    }
    if args.query_id:
        cand["query_id"] = args.query_id
    arm = (getattr(args, "arm", "") or "").strip().upper()
    if not arm and args.query_id and queries:
        arm = _query_arm(queries, args.query_id).upper()
    if arm:
        cand["arm"] = arm
    for c in (getattr(args, "caveat", None) or []):
        cand.setdefault("caveats", []).append(c)
    return cand


def _normalize_file_candidate(obj: dict, queries: dict | None = None) -> dict:
    url = (obj.get("url") or obj.get("apply_url") or obj.get("original_url") or obj.get("link") or "").strip()
    src = obj.get("source") or obj.get("source_id") or obj.get("discovery_platform") or ""
    sid, plat = _source_id_from_input(src, url)
    cand = {
        "url": url, "company": obj.get("company") or "", "title": obj.get("title") or "",
        "location": obj.get("location") or "", "source": src, "source_id": sid,
        "source_platform": obj.get("source_platform") or plat,
    }
    if obj.get("query_id"):
        cand["query_id"] = obj["query_id"]
    arm = str(obj.get("arm") or "").strip().upper()
    if arm not in ("A", "B"):
        arm = ""
    if not arm and obj.get("query_id") and queries:
        arm = _query_arm(queries, obj["query_id"]).upper()
    if arm:
        cand["arm"] = arm
    if obj.get("caveats"):
        cand["caveats"] = [str(x) for x in obj["caveats"]] if isinstance(obj["caveats"], list) else [str(obj["caveats"])]
    if obj.get("posted_hint"):
        cand["posted_hint"] = obj["posted_hint"]
    return cand


def cmd_submit(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    candidates: list[dict] = []
    if args.file:
        if args.file == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.file, "r", encoding="utf-8") as f:
                data = json.load(f)
        if isinstance(data, dict):
            data = [data]
        if not isinstance(data, list):
            print("Candidate file must contain one JSON object or a list of objects.")
            return 1
        candidates.extend(_normalize_file_candidate(x, queries) for x in data if isinstance(x, dict))
    if args.url:
        candidates.append(_normalize_cli_candidate(args, queries))
    if not candidates:
        print("Give --url ... or --file path.json")
        return 1
    run = {
        "id": "run-" + now_utc().strftime("%Y%m%d%H%M%S") + "-submit",
        "type": "submit-batch", "started_at": iso(), "finished_at": None, "queries": [],
        "found": 0, "valid": 0, "new": 0, "duplicates": 0, "rejected": 0, "unverified": 0,
        "errors": [], "outcomes": [], "source_ids": sorted({c.get("source_id") for c in candidates if c.get("source_id")}),
    }
    new_jobs = []
    for cand in candidates:
        if not cand.get("url"):
            print("Skipped a candidate with no URL.")
            continue
        outcome = process_candidate(db, cand, root, profile, companies, settings)
        o = outcome.get("outcome")
        run["found"] += 1
        if o == "new_verified":
            run["new"] += 1; run["valid"] += 1
            rec = outcome.get("record") or {}
            new_jobs.append(rec)
            print(f"NEW   {rec.get('company')} | {rec.get('title')} | {rec.get('location')} | score {rec.get('match_score')} tier {rec.get('rank_tier')}")
        elif o in ("duplicate", "duplicate_rejected", "updated", "seed_known"):
            if o != "duplicate_rejected":
                run["valid"] += 1
            if o in ("duplicate", "duplicate_rejected"):
                run["duplicates"] += 1
            print(f"{o.upper():13} {outcome.get('record', {}).get('company', '')} | {outcome.get('record', {}).get('title', '')} | {outcome.get('reasons', [''])[0]}")
        elif o in ("rejected", "expired"):
            run["rejected"] += 1
            rec = outcome.get("record") or {}
            print(f"REJECTED {rec.get('company', '')} | {rec.get('title', '')} | {'; '.join(outcome.get('reasons', [])[:4])}")
        else:
            run["unverified"] += 1
            print(f"UNVERIFIED {cand.get('company', '')} | {cand.get('title', '')} | {'; '.join(outcome.get('reasons', [])[:2])}")
        run["outcomes"].append({"input": cand, "outcome": o, "job_id": outcome.get("job_id"), "reasons": outcome.get("reasons", [])[:4]})
    run["finished_at"] = iso()
    db["runs"].append(run)
    db["meta"]["last_cycle_at"] = iso()
    db["meta"]["cycles"] = int(db["meta"].get("cycles", 0)) + 1
    if not args.no_journal:
        write_journal(root, db, profile, settings, companies, sources_reg, queries)
    _save_all(root, db, companies, queries, sources_reg)
    if not args.no_commit:
        if len(new_jobs) == 1:
            j = new_jobs[0]
            msg = f"Add verified job: {j.get('company')} - {j.get('title')} ({j.get('city')})"
        elif new_jobs:
            msg = f"Process {len(candidates)} candidates: {len(new_jobs)} new verified jobs"
        else:
            msg = f"Record candidate checks: {len(candidates)} processed, no new verified jobs"
        git_commit(root, msg)
    print(f"\nDone: {run['found']} candidates, {run['new']} new verified, {run['duplicates']} duplicates, {run['rejected']} rejected, {run['unverified']} unverified.")
    return 0


def cmd_sweep(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    if args.source != "linkedin":
        print("Only --source linkedin is implemented as an automatic sweep. Use submit or watch for other sources.")
        return 1
    print(f"LinkedIn guest sweep: window {'auto 2/12/24h' if args.window_hours is None else str(args.window_hours) + 'h'}, max {args.max_results} cards per query")
    run = sweep_linkedin(db, root, profile, settings, companies, queries,
                         query_ids=args.query or None, window_hours=args.window_hours,
                         max_results=args.max_results, max_queries=args.max_queries,
                         sleep_s=args.sleep)
    db["meta"]["last_cycle_at"] = iso()
    db["meta"]["cycles"] = int(db["meta"].get("cycles", 0)) + 1
    if not args.no_journal:
        write_journal(root, db, profile, settings, companies, sources_reg, queries)
    _save_all(root, db, companies, queries, sources_reg)
    if not args.no_commit:
        git_commit(root, f"Run LinkedIn guest sweep: {run['found']} candidates, {run['new']} new verified jobs")
    print(f"Sweep done: {run['found']} cards, {run['valid']} valid, {run['new']} new verified, {run['duplicates']} duplicates, {run['rejected']} rejected, {run['unverified']} unverified, {len(run['errors'])} errors.")
    return 0


def cmd_watch(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    if not args.all and not args.company:
        print("Give --all or --company NAME (repeatable).")
        return 1
    only = None if args.all else args.company
    run = watch_companies(db, root, profile, settings, companies, only=only,
                          include_all_tech=args.include_all_tech, max_per_company=args.max_per_company,
                          sleep_s=args.sleep)
    db["meta"]["last_cycle_at"] = iso()
    db["meta"]["cycles"] = int(db["meta"].get("cycles", 0)) + 1
    if not args.no_journal:
        write_journal(root, db, profile, settings, companies, sources_reg, queries)
    _save_all(root, db, companies, queries, sources_reg)
    if not args.no_commit:
        git_commit(root, f"Watch employer boards: {run['found']} candidates, {run['new']} new verified jobs")
    print(f"Watch done: {run['found']} candidates, {run['valid']} valid, {run['new']} new verified, {run['duplicates']} duplicates, {run['rejected']} rejected, {run['unverified']} unverified, {len(run['errors'])} errors.")
    return 0


def cmd_report(args):
    root = args.root
    db = store.load_db(_paths(root)["db"])
    print_report(db, since=args.since, sort=args.sort, include_seed=args.include_seed,
                 limit=args.limit, json_out=args.json, min_score=args.min_score, strong_only=args.strong)
    return 0


def cmd_scoreboard(args):
    root = args.root
    db = store.load_db(_paths(root)["db"])
    queries = load_json(_paths(root)["queries"], {"queries": []}) or {"queries": []}
    if args.json:
        out = {"source_stats": db.get("source_stats", {}), "query_stats": db.get("query_stats", {}), "arm_stats": db.get("arm_stats", {}), "tuning_log": db.get("tuning_log", [])}
        print(json.dumps(out, indent=2))
        return 0
    print("SOURCE SCOREBOARD")
    data = db.get("source_stats", {})
    if not data:
        print("  No source statistics yet.")
    else:
        print(f"  {'source':<22} {'found':>5} {'valid':>5} {'dup':>4} {'fp':>4} {'new':>4} {'entry':>6} {'tech':>5} {'sponsor':>7} {'precision':>9}")
        for sid, s in sorted(data.items(), key=lambda kv: (kv[1].get("new", 0), kv[1].get("valid", 0)), reverse=True):
            a = max(1, s.get("attempts", 0))
            print(f"  {sid:<22} {s.get('attempts',0):>5} {s.get('valid',0):>5} {s.get('duplicates',0):>4} {s.get('false_positives',0):>4} {s.get('new',0):>4} {100*s.get('entry_yes',0)/a:>5.0f}% {100*s.get('tech_yes',0)/a:>4.0f}% {100*s.get('sponsor_positive',0)/a:>6.0f}% {100*s.get('valid',0)/a:>8.0f}%")
    print("\nQUERY ARM SCOREBOARD (exp-004)")
    arms = db.get("arm_stats", {})
    if not arms:
        print("  No arm statistics yet. Run `python3 radar.py arm --activate` or submit candidates with arm A or B.")
    amap = {k: s for k, s in arms.items()}
    for arm in ("A", "B"):
        amap.setdefault(arm, {})
    print(f"  {'arm':<6} {'found':>5} {'valid':>5} {'dup':>4} {'fp':>4} {'new':>4} {'entry':>6} {'tech':>5} {'sponsor':>7} {'precision':>9}")
    for arm, s in sorted(amap.items()):
        a = max(1, s.get("attempts", 0))
        print(f"  {arm:<6} {s.get('attempts',0):>5} {s.get('valid',0):>5} {s.get('duplicates',0):>4} {s.get('false_positives',0):>4} {s.get('new',0):>4} {100*s.get('entry_yes',0)/a:>5.0f}% {100*s.get('tech_yes',0)/a:>4.0f}% {100*s.get('sponsor_positive',0)/a:>6.0f}% {100*s.get('valid',0)/a:>8.0f}%")
    by_arm = {"A": 0, "B": 0}
    by_query = {}
    for j in db.get("jobs", {}).values():
        if j.get("status") == "verified" and j.get("arm"):
            by_arm[j["arm"]] = by_arm.get(j["arm"], 0) + 1
            qid = j.get("query_id") or "no query id"
            by_query[qid] = by_query.get(qid, 0) + 1
    print("  Verified jobs by arm: " + ", ".join(f"{k}: {v}" for k, v in sorted(by_arm.items())))
    if by_query:
        print("  Verified jobs by query: " + ", ".join(f"{k}: {v}" for k, v in sorted(by_query.items())))
    print("\nQUERY SCOREBOARD")
    qs = db.get("query_stats", {})
    if not qs:
        print("  No query statistics yet.")
    else:
        qmap = {q["id"]: q for q in queries.get("queries", [])}
        print(f"  {'query':<34} {'status':<12} {'runs':>4} {'found':>5} {'valid':>5} {'dup':>4} {'fp':>4} {'new':>4} {'entry':>6} {'tech':>5} {'precision':>9}")
        for qid, s in sorted(qs.items(), key=lambda kv: (kv[1].get("new", 0), kv[1].get("valid", 0)), reverse=True):
            q = qmap.get(qid, {})
            a = max(1, s.get("attempts", 0))
            print(f"  {qid[:34]:<34} {q.get('status','active'):<12} {s.get('runs',0):>4} {s.get('attempts',0):>5} {s.get('valid',0):>5} {s.get('duplicates',0):>4} {s.get('false_positives',0):>4} {s.get('new',0):>4} {100*s.get('entry_yes',0)/a:>5.0f}% {100*s.get('tech_yes',0)/a:>4.0f}% {100*s.get('valid',0)/a:>8.0f}%")
    if db.get("tuning_log"):
        print("\nTUNING LOG")
        for t in db["tuning_log"][-10:]:
            print(f"  {(t.get('at') or '')[:10]} {t.get('target')}: {t.get('from')} -> {t.get('to')} ({t.get('reason')})")
    return 0


def cmd_tune(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    changes = tune(db, root, queries, sources_reg, settings)
    _save_all(root, db, companies, queries, sources_reg)
    if changes:
        for c in changes:
            print(f"Changed {c['target']}: {c['from']} -> {c['to']} ({c['reason']})")
    else:
        print("No tuning changes. Thresholds: runs >= %s and candidates >= %s per query." % (settings.get("tuning_min_runs", 3), settings.get("tuning_min_attempts", 6)))
    return 0


def cmd_arm(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    hour = args.hour if args.hour is not None else now_utc().hour
    arm = "A" if int(hour) % 2 == 1 else "B"
    arm_queries = [q for q in queries.get("queries", []) if q.get("experiment") == "exp-004" and str(q.get("arm")).upper() == arm and q.get("enabled", True) and q.get("status") != "retired"]
    state = {
        "experiment": "exp-004", "utc_hour": int(hour), "active_arm": arm,
        "rule": "odd UTC hours run arm A (top ATS bundle); even UTC hours run arm B (Dublin broad query and regional broad query)",
        "queries": [{"id": q["id"], "query": q.get("query"), "group": q.get("group")} for q in arm_queries],
        "activated_at": iso(),
    }
    if not args.no_save:
        save_json(os.path.join(root, "data", "active-arm.json"), state)
        db.setdefault("meta", {})["active_arm"] = arm
        db.setdefault("meta", {})["active_arm_hour_utc"] = int(hour)
        db.setdefault("arm_runs", []).append({"at": iso(), "experiment": "exp-004", "utc_hour": int(hour), "arm": arm, "query_ids": [q["id"] for q in arm_queries]})
        if not args.no_journal:
            write_journal(root, db, profile, settings, companies, sources_reg, queries)
        _save_all(root, db, companies, queries, sources_reg)
    print(f"exp-004 arm {arm} active for UTC hour {int(hour):02d} ({'odd' if int(hour) % 2 else 'even'} hour): {len(arm_queries)} queries")
    for q in arm_queries:
        print(f"  {q['id']}: {q.get('query')}")
    return 0


def cmd_journal(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    written = write_journal(root, db, profile, settings, companies, sources_reg, queries, day=args.day)
    if not args.no_commit:
        git_commit(root, f"Update journal for {args.day or now_utc().strftime('%Y-%m-%d')}")
    print("Wrote " + ", ".join(written))
    return 0


def cmd_verify(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    jid = args.job_id
    job = db.get("jobs", {}).get(jid)
    if not job:
        print(f"Job {jid} not found in verified jobs.")
        return 1
    raw = extract_job(job.get("original_url") or job.get("apply_url"), hints={"company": job.get("company"), "title": job.get("title"), "location": job.get("location")}, companies_registry=companies)
    now = iso()
    if raw.get("ok") and not raw.get("closed_signal"):
        job["last_verified_at"] = now
        job["verification_timestamp"] = now
        job["verified"] = True
        job["status"] = "verified"
        job.setdefault("verification", {})["checked_at"] = now
        print(f"LIVE: {job.get('company')} | {job.get('title')} | {job.get('original_url')}")
        msg = f"Re-verify job: {job.get('company')} - {job.get('title')} is still live"
    else:
        closed = raw.get("closed_signal") or raw.get("http_status") in (404, 410)
        job["last_verified_at"] = now
        job["verification_timestamp"] = now
        if closed:
            job["status"] = "expired"
            job["verified"] = False
            job.setdefault("change_log", []).append({"at": now, "changes": ["posting closed or no longer available"]})
            add_insight(db, f"Re-verification: {job.get('company')} - {job.get('title')} is no longer live ({raw.get('error') or 'closed'}).", "verification")
            print(f"EXPIRED: {job.get('company')} | {job.get('title')} | {raw.get('error') or 'closed signal'}")
            msg = f"Mark job expired: {job.get('company')} - {job.get('title')}"
        else:
            print(f"CHECK FAILED (kept verified): {raw.get('error') or raw.get('http_status')}")
            msg = f"Re-verify job check failed: {job.get('company')} - {job.get('title')}"
    if not args.no_journal:
        write_journal(root, db, profile, settings, companies, sources_reg, queries)
    _save_all(root, db, companies, queries, sources_reg)
    if not args.no_commit:
        git_commit(root, msg)
    return 0


def cmd_import_seed(args):
    root = args.root
    profile, settings, companies, sources_reg, queries = _context(root)
    db = store.load_db(_paths(root)["db"])
    try:
        result = store.import_seed(db, args.path)
    except FileNotFoundError:
        print(f"Seed file not found: {args.path}")
        return 1
    n = result["imported"]
    # The seed is a dedupe list for future candidates. It must not hide verified jobs.
    marked = 0
    verified_count = len([j for j in db.get("jobs", {}).values() if j.get("status") == "verified" and not j.get("is_seed")])
    if not args.no_journal:
        write_journal(root, db, profile, settings, companies, sources_reg, queries)
    _save_all(root, db, companies, queries, sources_reg)
    if not args.no_commit:
        git_commit(root, f"Import seed database: {n} roles")
    print(f"Imported {n} roles from {args.path} (container: {result.get('container')}, records seen: {result.get('records_seen')}, skipped as duplicates: {result.get('duplicates_skipped')}).")
    print(f"Seed keys: {len(db['seed'].get('keys', {}))}, URLs: {len(db['seed'].get('urls', {}))}. Existing jobs marked seed: {marked}. Verified unique jobs: {verified_count}.")
    print("Field mapping: platform -> source and ats; last_checked -> updated; application_status -> status. Original fields stay unchanged in the seed file.")
    if result.get("missing_counts"):
        print("Missing fields in source records: " + ", ".join(f"{k}={v}" for k, v in sorted(result['missing_counts'].items())))
    if result.get("source_values"):
        print("Source/platform values: " + ", ".join(f"{k}={v}" for k, v in sorted(result['source_values'].items(), key=lambda kv: -kv[1])[:12]))
    if result.get("status_values"):
        print("Status values: " + ", ".join(f"{k}={v}" for k, v in sorted(result['status_values'].items(), key=lambda kv: -kv[1])[:8]))
    return 0


def cmd_status(args):
    root = args.root
    db = store.load_db(_paths(root)["db"])
    jobs = [j for j in db.get("jobs", {}).values() if j.get("status") == "verified" and not j.get("is_seed")]
    print(f"Repo: {root}")
    print(f"Verified unique jobs: {len(jobs)} | Strong open: {sum(1 for j in jobs if is_strong_alert(j))} | Rejected: {len(db.get('rejected', {}))}")
    print(f"Submissions: {len(db.get('submissions', []))} | Runs: {len(db.get('runs', []))} | Alerts: {len(db.get('alerts', []))}")
    print(f"Seed roles: {db.get('seed', {}).get('count', 0)} | Last cycle: {db.get('meta', {}).get('last_cycle_at')}")
    by_tier = {}
    for j in jobs:
        by_tier[j.get("rank_tier", 5)] = by_tier.get(j.get("rank_tier", 5), 0) + 1
    print("Jobs by tier: " + ", ".join(f"tier {k}: {v}" for k, v in sorted(by_tier.items())))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="radar.py", description="Ireland tech job radar for Pre Maurya")
    p.add_argument("--root", default=ROOT, help="Repo root (default: folder that contains radar.py)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("submit", help="submit one candidate or a JSON file")
    sp.add_argument("--company", default="")
    sp.add_argument("--title", default="")
    sp.add_argument("--location", default="")
    sp.add_argument("--url", default="")
    sp.add_argument("--source", default="", help="Discovery source id, eg linkedin-guest, google-ats-greenhouse, reddit-develeire")
    sp.add_argument("--source-platform", default="")
    sp.add_argument("--query-id", default="")
    sp.add_argument("--arm", default="", type=lambda x: x.strip().upper(), choices=["A", "B"], help="exp-004 query arm: A or B")
    sp.add_argument("--caveat", action="append", default=[], help="caveat to show on the job record (repeatable)")
    sp.add_argument("--file", default="", help="JSON file with one candidate or a list (use - for stdin)")
    sp.add_argument("--no-journal", action="store_true")
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_submit)

    sp = sub.add_parser("sweep", help="run registered discovery queries")
    sp.add_argument("--source", default="linkedin")
    sp.add_argument("--query", action="append", default=[], help="query id or group (repeatable)")
    sp.add_argument("--window-hours", type=float, default=None, help="override adaptive 2/12/24 hour windows")
    sp.add_argument("--max-results", type=int, default=5)
    sp.add_argument("--max-queries", type=int, default=None)
    sp.add_argument("--sleep", type=float, default=None, help="seconds between job fetches")
    sp.add_argument("--no-journal", action="store_true")
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_sweep)

    sp = sub.add_parser("watch", help="recheck employer ATS boards")
    sp.add_argument("--company", action="append", default=[])
    sp.add_argument("--all", action="store_true")
    sp.add_argument("--include-all-tech", action="store_true")
    sp.add_argument("--max-per-company", type=int, default=None)
    sp.add_argument("--sleep", type=float, default=0.2)
    sp.add_argument("--no-journal", action="store_true")
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_watch)

    sp = sub.add_parser("report", help="list new verified jobs")
    sp.add_argument("--since", default=None, help="YYYY-MM-DD of first_seen date (default today UTC)")
    sp.add_argument("--sort", choices=["newest", "rank"], default="newest")
    sp.add_argument("--limit", type=int, default=None)
    sp.add_argument("--json", action="store_true")
    sp.add_argument("--include-seed", action="store_true")
    sp.add_argument("--min-score", type=float, default=None)
    sp.add_argument("--strong", action="store_true")
    sp.set_defaults(func=cmd_report)

    sp = sub.add_parser("scoreboard", help="query and source performance scoreboard")
    sp.add_argument("--json", action="store_true")
    sp.set_defaults(func=cmd_scoreboard)

    sp = sub.add_parser("tune", help="apply learning-loop tuning rules")
    sp.set_defaults(func=cmd_tune)

    sp = sub.add_parser("arm", help="activate or show the exp-004 query arm for a UTC hour")
    sp.add_argument("--hour", type=int, default=None, help="UTC hour (default: current UTC hour)")
    sp.add_argument("--no-save", action="store_true")
    sp.add_argument("--no-journal", action="store_true")
    sp.set_defaults(func=cmd_arm)

    sp = sub.add_parser("journal", help="regenerate journal files")
    sp.add_argument("--day", default=None)
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_journal)

    sp = sub.add_parser("verify", help="re-verify one stored job")
    sp.add_argument("job_id")
    sp.add_argument("--no-journal", action="store_true")
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_verify)

    sp = sub.add_parser("import-seed", help="import an existing seen jobs database")
    sp.add_argument("path")
    sp.add_argument("--no-journal", action="store_true")
    sp.add_argument("--no-commit", action="store_true")
    sp.set_defaults(func=cmd_import_seed)

    sp = sub.add_parser("status", help="short status summary")
    sp.set_defaults(func=cmd_status)
    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
