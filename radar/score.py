"""Match score, rank tier and ordering."""
from __future__ import annotations

import datetime as dt
import re

from .classify import IE_COUNTIES, IE_PLACES
from .util import age_hours, lower_norm, parse_iso

WEIGHTS = {
    "experience_fit": 0.22,
    "graduate_status": 0.13,
    "technical_relevance": 0.18,
    "skills_match": 0.12,
    "ireland_location": 0.10,
    "freshness": 0.10,
    "employer_quality": 0.05,
    "sponsorship_potential": 0.05,
    "progression": 0.05,
}

PROFILE_SKILLS = [
    "Python", "Java", "JavaScript", "TypeScript", "C", "C++", "C#", "Go", "Rust", "PHP",
    ".NET", "React", "Angular", "Node.js", "Django", "FastAPI", "Flask", "Spring",
    "REST APIs", "GraphQL", "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform",
    "CI/CD", "Linux", "Git", "SQL", "PostgreSQL", "MySQL", "MongoDB", "Redis", "Kafka",
    "Spark", "Airflow", "dbt", "Snowflake", "Databricks", "Power BI", "Tableau",
    "Machine Learning", "AI", "Generative AI", "LLMs", "MLOps", "PyTorch", "TensorFlow",
    "NLP", "Computer Vision", "Data Engineering", "Data Analytics", "Cybersecurity", "SOC",
    "SIEM", "Penetration Testing", "QA", "Selenium", "Cypress", "Playwright", "Test Automation",
    "Embedded", "Firmware", "RTOS", "IoT", "FPGA", "Robotics", "Technical Support",
    "Solutions Engineering", "Agile", "Jira", "Git", "Microservices", "Observability",
]

SPONSORSHIP_SCORE = {
    "Explicitly sponsors": 1.0,
    "Sponsorship possible or unclear": 0.55,
    "Requires existing work authorisation": 0.35,
    "No sponsorship": 0.15,
}


def freshness_score(posted_at: str | None, approx: bool = False) -> tuple[float, float | None]:
    h = age_hours(posted_at)
    if h is None:
        return 0.4, None
    if h <= 2:
        s = 1.0
    elif h <= 12:
        s = 0.92
    elif h <= 24:
        s = 0.85
    elif h <= 72:
        s = 0.72
    elif h <= 168:
        s = 0.58
    elif h <= 720:
        s = 0.35
    else:
        s = 0.15
    if approx:
        s = max(0.1, s - 0.08)
    return s, h


def employer_quality(company: str, companies_registry: dict | None) -> tuple[float, str]:
    comp = lower_norm(company)
    tiers = (companies_registry or {}).get("companies", [])
    for c in tiers:
        names = [c.get("name", "")] + list(c.get("aliases", []))
        if any(lower_norm(n) == comp for n in names if n):
            tier = c.get("tier", 3)
            score = {1: 1.0, 2: 0.8, 3: 0.6}.get(tier, 0.6)
            return score, f"tier {tier} ({c.get('category', 'employer')})"
    return 0.55, "unranked employer"


def compute_score(record: dict, companies_registry: dict | None = None, profile: dict | None = None) -> dict:
    exp = record.get("entry_level")
    if exp is True:
        exp_fit = 1.0 if record.get("exact_entry") else 0.92
    elif exp == "unclear":
        exp_fit = 0.45
    else:
        exp_fit = 0.1
    if record.get("experience_requirement", "").startswith("1-2 years"):
        exp_fit = min(exp_fit, 0.72)

    if record.get("is_intern") or record.get("is_graduate") or record.get("exact_entry"):
        grad_status = 1.0
    elif exp is True:
        grad_status = 0.8
    elif exp == "unclear":
        grad_status = 0.4
    else:
        grad_status = 0.1

    tech_rel = float(record.get("technical_relevance", 0.6))
    skills = set(record.get("technologies", []))
    wanted = set((profile or {}).get("skills", PROFILE_SKILLS))
    if skills:
        overlap = len(skills & wanted) / max(1, min(len(skills), 10))
        skills_match = min(1.0, 0.35 + 0.65 * overlap)
    else:
        skills_match = 0.3

    loc = record.get("location_class", {})
    if loc.get("valid"):
        if loc.get("arrangement") == "Remote" and (loc.get("city") or "").lower() in ("ireland", ""):
            loc_score = 0.95
        elif loc.get("city") and loc.get("city").lower() != "dublin":
            loc_score = 1.0
        else:
            loc_score = 0.9
    else:
        loc_score = 0.0

    fresh_score, age_h = freshness_score(record.get("posted_at"), bool(record.get("posted_approx")))
    emp_score, emp_note = employer_quality(record.get("company", ""), companies_registry)
    sponsor_score = SPONSORSHIP_SCORE.get(record.get("sponsorship", "Sponsorship possible or unclear"), 0.55)

    # Progression: graduate programmes, broad tech stacks and strong employers.
    prog = 0.5
    if record.get("is_graduate") or record.get("is_intern"):
        prog += 0.25
    if exp is True:
        prog += 0.1
    if len(skills) >= 4:
        prog += 0.1
    prog = min(1.0, prog)

    parts = {
        "experience_fit": round(exp_fit, 3),
        "graduate_status": round(grad_status, 3),
        "technical_relevance": round(tech_rel, 3),
        "skills_match": round(skills_match, 3),
        "ireland_location": round(loc_score, 3),
        "freshness": round(fresh_score, 3),
        "employer_quality": round(emp_score, 3),
        "sponsorship_potential": round(sponsor_score, 3),
        "progression": round(prog, 3),
    }
    total = sum(parts[k] * WEIGHTS[k] for k in WEIGHTS)
    # Small penalty for eligibility warnings, never a rejection.
    if record.get("eligibility_notes"):
        total -= 0.04
    total = max(0.0, min(1.0, total))
    return {
        "match_score": round(total, 3),
        "score_breakdown": parts,
        "weights": WEIGHTS,
        "age_hours": round(age_h, 2) if age_h is not None else None,
        "employer_quality_note": emp_note,
    }


def rank_tier(record: dict) -> int:
    """1 best, 5 weakest. Ranking order from the brief.

    A missing posting date is unknown and is never ranked as a fresh or new role.
    """
    if record.get("posted_unknown") or not record.get("posted_at"):
        return 5
    age_h = age_hours(record.get("posted_at"))
    fresh = age_h is not None and age_h <= 168  # fresh = posted within 7 days
    if not fresh:
        return 5
    exp = record.get("entry_level")
    if exp is True and (record.get("exact_entry") or record.get("min_years") == 0):
        return 1
    if record.get("is_intern") or record.get("is_graduate"):
        return 2
    if exp is True:
        return 3
    return 4


def sort_newest(records: list[dict]) -> list[dict]:
    """Newest first, then entry-level fit, technical match, sponsorship, employer quality."""
    def key(r):
        posted = None if r.get("posted_unknown") else parse_iso(r.get("posted_at"))
        ts = posted.timestamp() if posted else 0
        sb = r.get("score_breakdown", {})
        return (-ts, r.get("rank_tier", 5), -float(sb.get("experience_fit", 0)),
                -float(sb.get("technical_relevance", 0)), -float(sb.get("sponsorship_potential", 0)),
                -float(sb.get("employer_quality", 0)), -float(r.get("match_score", 0)))
    return sorted(records, key=key)


def sort_ranked(records: list[dict]) -> list[dict]:
    """Fresh exact entry-level first, then fresh graduate/intern, fresh 0-1, unclear, older."""
    def key(r):
        posted = None if r.get("posted_unknown") else parse_iso(r.get("posted_at"))
        ts = posted.timestamp() if posted else 0
        sb = r.get("score_breakdown", {})
        return (r.get("rank_tier", 5), -float(sb.get("experience_fit", 0)),
                -float(sb.get("technical_relevance", 0)), -float(sb.get("sponsorship_potential", 0)),
                -float(sb.get("employer_quality", 0)), -ts, -float(r.get("match_score", 0)))
    return sorted(records, key=key)


def is_strong_alert(record: dict, min_score: float = 0.68) -> bool:
    if record.get("status") != "verified":
        return False
    if record.get("rank_tier", 5) > 3:
        return False
    if record.get("entry_level") is not True:
        return False
    return float(record.get("match_score", 0)) >= min_score
