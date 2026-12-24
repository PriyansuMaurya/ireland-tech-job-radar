"""Daily progress report for Pre: reports/daily/YYYY-MM-DD.md.

Eleven fixed sections, 500 to 1000 words, shields.io badges, tables and emoji.
Green marks new or success, blue marks open, amber marks a warning, red marks a failure.
"""
from __future__ import annotations

from collections import Counter

from .report import verified_jobs
from .score import is_strong_alert, sort_newest
from .util import md_escape, now_utc, truncate

BADGE = "https://img.shields.io/badge/{label}-{value}-{color}?style=flat-square"


def badge(label: str, value, color: str) -> str:
    return f"![{label}]({BADGE.format(label=str(label).replace(' ', '%20'), value=str(value).replace(' ', '%20').replace('-', '--').replace('_', '__'), color=color)})"


def _table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        out.append("| " + " | ".join(md_escape(str(c)) for c in row) + " |")
    return "\n".join(out)


def _pct(a: int, b: int) -> str:
    return f"{(100.0 * a / b):.0f}%" if b else "n/a"


def _posted(r: dict) -> str:
    if r.get("posted_unknown") or not r.get("posted_at"):
        return "Unknown (amber)"
    return str(r.get("posted_at"))[:10]


def _shape_for_query(qid: str, q: dict) -> str:
    if q.get("arm"):
        return f"Arm {q.get('arm')}: {q.get('group', 'search arm')}"
    if q.get("adapter") == "linkedin-guest":
        return "LinkedIn guest title query"
    if qid.startswith("google-gh"):
        return "Google: Greenhouse site query"
    if qid.startswith("google-lever"):
        return "Google: Lever site query"
    if qid.startswith("google-ashby"):
        return "Google: Ashby site query"
    if qid.startswith("linkedin"):
        return "LinkedIn guest title query"
    return q.get("group", "Other query")


def _arm_query(j: dict) -> str:
    arm = str(j.get("arm") or "").strip().upper()
    qid = str(j.get("query_id") or "").strip()
    if arm and qid:
        return f"{arm} / {qid}"
    return f"{arm or '-'} / {qid or '-'}"


def _reason_short(codes: list[str]) -> str:
    text = "; ".join(codes[:2]) or "rejected"
    return text.replace("experience_too_senior", "experience 2+ years").replace("location_not_ireland", "not Republic of Ireland") \
        .replace("not_technology_role", "not a technology role").replace("scraped_aggregator_posting", "scraped aggregator repost")


def render_daily_report(db: dict, day: str, companies_reg: dict, sources_reg: dict, queries_reg: dict) -> str:
    jobs_all = verified_jobs(db, include_seed=False)
    jobs_today = sort_newest([j for j in jobs_all if (j.get("first_seen") or "")[:10] == day])
    runs = [r for r in db.get("runs", []) if (r.get("started_at") or "")[:10] == day]
    subs = [s for s in db.get("submissions", []) if (s.get("at") or "")[:10] == day]
    rej_ids = {s.get("job_id") for s in subs if s.get("outcome") == "rejected" and s.get("job_id")}
    rejected = [db["rejected"][i] for i in rej_ids if i in db.get("rejected", {})]
    dup_events = [s for s in subs if s.get("outcome") == "duplicate"]
    strong = [j for j in jobs_today if is_strong_alert(j)]
    arms = db.get("arm_stats", {})
    meta = db.get("meta", {})
    active_arm = meta.get("active_arm") or "not set"
    unresolved = [j for j in jobs_all if j.get("needs_original")]
    seed = db.get("seed", {})
    blocked = [s for s in sources_reg.get("sources", []) if s.get("access") == "blocked"]

    lines: list[str] = []
    lines.append(f"# Daily progress report - {day}")
    lines.append("")
    lines.append(" ".join([
        badge("verified today", len(jobs_today), "brightgreen" if jobs_today else "blue"),
        badge("strong", len(strong), "brightgreen" if strong else "blue"),
        badge("rejected", len(rejected), "red" if rejected else "blue"),
        badge("duplicates", len(dup_events), "blue"),
        badge("seed roles", seed.get("count", 0), "brightgreen" if seed.get("count", 0) >= 300 else "orange"),
        badge("active arm", active_arm, "blue"),
    ]))
    lines.append("")
    lines.append("> Ireland technology job radar. Verified roles only. Nothing was applied to and no employer was contacted.")
    lines.append("")

    # 1 Headline numbers
    lines.append("## 1. Headline numbers")
    lines.append("")
    lines.append(_table(["Metric", "Value", "Signal"], [
        ["Verified roles discovered today", len(jobs_today), "green" if jobs_today else "blue"],
        ["Strong open roles today", len(strong), "green" if strong else "blue"],
        ["Rejected false positives", len(rejected), "red" if rejected else "blue"],
        ["Duplicates collapsed today", len(dup_events), "blue"],
        ["Verified unique roles in pipeline", len(jobs_all), "green"],
        ["Seed roles loaded for dedupe", seed.get("count", 0), "green" if seed.get("count") else "amber"],
    ]))
    lines.append("")

    # 2 New verified roles
    lines.append("## 2. New verified roles with links")
    lines.append("")
    if jobs_today:
        rows = []
        for j in jobs_today:
            posted = _posted(j)
            signal = "new" if not j.get("posted_unknown") else "date unknown"
            warning = "amber" if j.get("posted_unknown") else "green"
            rows.append([f"[{j.get('title')}]({j.get('original_url')})", j.get("company"), posted,
                         f"{j.get('match_score')} / tier {j.get('rank_tier')} ({warning})", _arm_query(j)])
        lines.append(_table(["Role", "Company", "Posted", "Score", "Arm / query"], rows))
        lines.append("")
        caveat_jobs = [j for j in jobs_today if j.get("caveats") and j.get("company") in ("Foxit", "eBay", "mthree", "Qualcomm", "Canonical")]
        for j in caveat_jobs:
            lines.append(f"- **{j.get('company')} caveat:** " + truncate("; ".join(j["caveats"]), 180))
        if any(j.get("posted_unknown") for j in jobs_today):
            lines.append("- **Posting date rule:** a missing posting date stays unknown and is never ranked as a new or fresh role.")
        lines.append("")
    else:
        lines.append("No new verified roles today.")
        lines.append("")

    # 3 Rejected
    lines.append("## 3. Rejected and why")
    lines.append("")
    if rejected:
        rows = [[r.get("company"), r.get("title"), r.get("location"), _reason_short(r.get("rejection_codes", []))] for r in rejected]
        lines.append(_table(["Company", "Role", "Location", "Reason"], rows))
    else:
        lines.append("No rejected candidates today.")
    lines.append("")

    # 4 Duplicates
    lines.append("## 4. Duplicates collapsed")
    lines.append("")
    if dup_events:
        rows = [[(d.get("at") or "")[11:19], d.get("company") or d.get("input", {}).get("company"),
                 d.get("title") or d.get("input", {}).get("title"), d.get("job_id"),
                 "; ".join(d.get("reasons", []))] for d in dup_events]
        lines.append(_table(["Time UTC", "Company", "Role", "Kept job", "Match"], rows))
    else:
        lines.append("No duplicate submissions today.")
    lines.append("")

    # 5 Query performance by shape
    lines.append("## 5. Query performance by shape")
    lines.append("")
    qmap = {q["id"]: q for q in queries_reg.get("queries", [])}
    shape_stats: dict[str, dict] = {}
    for qid, st in db.get("query_stats", {}).items():
        if not st.get("attempts"):
            continue
        q = qmap.get(qid, {})
        shape = _shape_for_query(qid, q)
        bucket = shape_stats.setdefault(shape, {"attempts": 0, "valid": 0, "new": 0, "duplicates": 0, "fp": 0})
        for k_src, k_dst in (("attempts", "attempts"), ("valid", "valid"), ("new", "new"), ("duplicates", "duplicates"), ("false_positives", "fp")):
            bucket[k_dst] += st.get(k_src, 0)
    if shape_stats:
        rows = [[shape, s["attempts"], s["valid"], s["new"], s["duplicates"], s["fp"], _pct(s["valid"], s["attempts"])]
                for shape, s in sorted(shape_stats.items(), key=lambda kv: (-kv[1]["new"], kv[0]))]
        lines.append(_table(["Query shape", "Found", "Valid", "New", "Duplicates", "False positives", "Precision"], rows))
    else:
        lines.append("No query statistics yet.")
    rows = []
    for arm in ("A", "B"):
        s = arms.get(arm, {})
        rows.append([arm, s.get("attempts", 0), s.get("valid", 0), s.get("new", 0), _pct(s.get("valid", 0), s.get("attempts", 0))])
    lines.append("")
    lines.append(_table(["exp-004 arm", "Found", "Valid", "New", "Precision"], rows))
    lines.append("")

    # 6 ATS and source health
    lines.append("## 6. ATS and source health")
    lines.append("")
    src_rows = []
    for sid, st in sorted(db.get("source_stats", {}).items(), key=lambda kv: (-kv[1].get("new", 0), -kv[1].get("attempts", 0))):
        if not st.get("attempts"):
            continue
        ok = st.get("valid", 0) / max(1, st.get("attempts", 0))
        color = "green" if ok >= 0.5 else ("amber" if ok > 0 else "red")
        src_rows.append([sid, st.get("attempts", 0), st.get("valid", 0), st.get("new", 0),
                         st.get("false_positives", 0), _pct(st.get("valid", 0), st.get("attempts", 0)), color])
    if src_rows:
        lines.append(_table(["Source or ATS", "Found", "Valid", "New", "False positives", "Precision", "Health"], src_rows))
    else:
        lines.append("No source statistics yet.")
    if blocked:
        lines.append("")
        lines.append("Blocked automated sources (red): " + ", ".join(f"{s.get('name')} ({s.get('access')})" for s in blocked[:6]) + ".")
    lines.append("")

    # 7 Gaps and blockers
    lines.append("## 7. Gaps and blockers")
    lines.append("")
    lines.append(f"- **Original URL gaps:** {len(unresolved)} verified role(s) still need an original employer or ATS URL. Status: {'amber' if unresolved else 'green'}.")
    if unresolved:
        lines.append("- " + "; ".join(f"{j.get('company')} - {j.get('title')}" for j in unresolved[:6]))
    seed_note = ""
    if seed.get("truncated"):
        seed_note = f" The attached seed file was truncated at 1,000,000 characters; about {seed.get('expected_roles') or 349} roles are expected. Re-supply the full file to load the rest."
    lines.append(f"- **Seed database:** {seed.get('count', 0)} roles loaded. Status: {'green' if seed.get('count', 0) >= 300 else 'amber'}.{seed_note}")
    lines.append(f"- **Access blocks:** IrishJobs.ie returns 403 and Jobs.ie returns a JavaScript shell. Some Workday tenants return 429. Status: red where access fails.")
    lines.append("- **Arm scheduler:** arm A runs on odd UTC hours and arm B on even UTC hours. Search-engine hits must be submitted with the matching query id or arm.")
    lines.append("")

    # 8 What changes tomorrow
    lines.append("## 8. What changes tomorrow")
    lines.append("")
    next_arm = "A (top ATS bundle)" if active_arm != "A" else "B (Dublin and regional broad queries)"
    lines.append(f"- Next scheduled arm switch: {next_arm}.")
    lines.append("- Continue ATS watchlists for verified employers and recheck expiring or missing-date roles.")
    lines.append("- Resolve remaining original-URL gaps and add verified ATS boards for new employers.")
    lines.append("- Keep the leadership rules fixed: no 2+ years roles, no non-Ireland roles, no agency ads that hide the employer, no applications.")
    lines.append("")

    # 9 Sponsorship evidence
    lines.append("## 9. Sponsorship evidence found")
    lines.append("")
    sponsor_counts = Counter(j.get("sponsorship") for j in jobs_today)
    if sponsor_counts:
        lines.append(_table(["Category", "Roles today"], [[k, v] for k, v in sponsor_counts.most_common()]))
        lines.append("")
        explicit = [j for j in jobs_today if j.get("sponsorship") != "Sponsorship possible or unclear"]
        if explicit:
            ev_rows = []
            for j in explicit:
                ev = "; ".join(j.get("sponsorship_evidence") or []) or j.get("work_authorisation", "")
                ev_rows.append([j.get("company"), j.get("sponsorship"), truncate(ev, 140)])
            lines.append(_table(["Company", "Category", "Evidence"], ev_rows))
        lines.append("All other roles have no sponsorship statement in the posting, so they stay in the unclear category.")
    else:
        lines.append("No new sponsorship evidence today.")
    lines.append("")

    # 10 Pipeline state
    lines.append("## 10. Pipeline state counts")
    lines.append("")
    tiers = Counter(j.get("rank_tier", 5) for j in jobs_all)
    lines.append(_table(["State", "Count"], [
        ["Verified unique roles", len(jobs_all)],
        ["Strong open roles", sum(1 for j in jobs_all if is_strong_alert(j))],
        ["Rejected records", len(db.get("rejected", {}))],
        ["Submissions logged", len(db.get("submissions", []))],
        ["Runs logged", len(db.get("runs", []))],
        ["Alerts raised", len(db.get("alerts", []))],
        ["Jobs in tier 1 / 2 / 3 / 4 / 5", f"{tiers.get(1, 0)} / {tiers.get(2, 0)} / {tiers.get(3, 0)} / {tiers.get(4, 0)} / {tiers.get(5, 0)}"],
        ["Original URL gaps", len(unresolved)],
    ]))
    lines.append("")

    # 11 Links
    lines.append("## 11. Journal and scoreboard links")
    lines.append("")
    jbase = f"{day}.md"
    lines.append(f"- [Daily journal](../../daily/{day}.md)")
    lines.append(f"- [Verified jobs record](../../jobs/{jbase})")
    lines.append("- [Metrics and scoreboard](../../metrics.md)")
    lines.append("- [Sources](../../sources.md)")
    lines.append("- [Queries](../../queries.md)")
    lines.append("- [Companies](../../companies.md)")
    lines.append("- [Experiments](../../experiments.md)")
    lines.append("- [Job search knowledge](../../knowledge/job-search.md)")
    lines.append("")
    return "\n".join(lines)


def word_count(text: str) -> int:
    return len([w for w in text.replace("#", " ").split() if any(ch.isalnum() for ch in w)])
