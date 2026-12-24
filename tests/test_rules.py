import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from radar.classify import (  # noqa: E402
    classify_experience, classify_job_type, classify_location, classify_sponsorship, classify_tech,
    extract_salary,
)
import json  # noqa: E402
import tempfile  # noqa: E402

from radar.score import is_strong_alert, rank_tier, sort_newest  # noqa: E402
from radar.store import import_seed, norm_company, norm_title  # noqa: E402


class LocationTests(unittest.TestCase):
    def test_irish_cities_and_counties(self):
        for loc in ["Dublin, Ireland", "Cork", "Galway, County Galway, Ireland", "Limerick", "Waterford",
                    "Kilkenny", "Athlone, Westmeath", "Sligo", "Castlebar, Mayo", "Naas, Kildare",
                    "Navan, Meath", "Bray, Wicklow", "Ennis, Clare", "Tralee, Kerry", "Letterkenny, Donegal",
                    "Clonmel, Tipperary", "Portlaoise, Laois", "Mullingar, Westmeath", "Tullamore, Offaly",
                    "Longford", "Roscommon", "Carrick-on-Shannon, Leitrim", "Cavan", "Monaghan", "Carlow",
                    "Wexford", "Dundalk, Louth", "Ireland"]:
            r = classify_location(loc, "Software engineer role in Ireland.")
            self.assertTrue(r["valid"], loc)

    def test_remote_ireland(self):
        self.assertTrue(classify_location("Remote", "This is a fully remote role. You must be based in Ireland.")["valid"])
        self.assertTrue(classify_location("Remote, Ireland", "Fully remote within Ireland.")["valid"])
        self.assertFalse(classify_location("Remote", "Remote role. Must be based in the United States.")["valid"])
        self.assertFalse(classify_location("Remote - US", "Work from anywhere.")["valid"])
        self.assertFalse(classify_location("Remote (EMEA)", "Work from anywhere in EMEA.")["valid"])

    def test_not_ireland(self):
        for loc in ["Belfast, Northern Ireland", "London, United Kingdom", "Dublin, OH, USA", "Dublin, California",
                    "New York, NY", "Bangalore, India", "Warsaw, Poland", "Toronto, Canada"]:
            self.assertFalse(classify_location(loc, "Software engineer.")["valid"], loc)

    def test_hybrid_and_remote(self):
        r = classify_location("Dublin, Ireland", "Hybrid working, 2 days per week in the office.")
        self.assertTrue(r["valid"])
        self.assertEqual(r["arrangement"], "Hybrid")
        r = classify_location("Cork, Ireland", "This role is fully remote and Ireland-based.")
        self.assertEqual(r["arrangement"], "Remote")


class TechTests(unittest.TestCase):
    def test_tech_titles(self):
        for title in ["Graduate Software Engineer", "Junior Backend Developer", "Software Engineer I",
                      "Associate Data Engineer", "Cloud Support Engineer", "SOC Analyst", "QA Engineer",
                      "Machine Learning Intern", "Embedded Software Engineer", "Technical Support Engineer",
                      "Forward Deployed Engineer", "Associate Solutions Architect", "DevOps Engineer"]:
            self.assertTrue(classify_tech(title, "Python, AWS, SQL, Linux, Docker, git and APIs.")["is_tech"], title)

    def test_non_tech_titles(self):
        for title in ["Account Executive, Commercial", "Customer Success Manager", "Marketing Manager",
                      "Recruiter", "Finance Analyst", "Mechanical Engineer", "Quality Engineer",
                      "Business Development Representative", "Office Administrator", "Staff Nurse",
                      "Warehouse Operative", "Barista"]:
            self.assertFalse(classify_tech(title, "Work with our technology team and products.")["is_tech"], title)


class ExperienceTests(unittest.TestCase):
    def test_entry_allowed(self):
        cases = [
            ("Graduate Software Engineer", "Join our graduate programme. No experience required."),
            ("Software Engineer, New Grad", "New grad candidates should have no more than 18 months of professional experience."),
            ("Software Engineer, Intern (Summer or Winter)", "Internship for students."),
            ("Junior Developer", "0-1 years experience with Python."),
            ("Software Engineer I", "Build APIs and services."),
            ("Associate Software Engineer", "Early-career engineering role. 0-12 months experience."),
            ("Associate Data Engineer", "Recent graduate role. 1-2 years experience is acceptable for graduates."),
            ("Graduate QA Engineer", "Final year students welcome."),
            ("Trainee Software Developer", "Trainee programme."),
            ("Technology Associate", "University graduate programme."),
        ]
        for title, desc in cases:
            r = classify_experience(title, desc)
            self.assertTrue(r["eligible"], f"{title} {r}")
            self.assertIs(r["entry_level"], True, f"{title} {r}")

    def test_reject_senior(self):
        cases = [
            ("Senior Software Engineer", "5+ years of experience."),
            ("Software Engineer II", "3 years of experience in Java."),
            ("Staff Engineer", "Build systems."),
            ("Principal Engineer", "Lead architecture."),
            ("Engineering Manager", "Manage a team."),
            ("Lead Developer", "2+ years leading projects."),
            ("Software Engineer", "Minimum of 2 years professional experience required."),
            ("Associate Software Engineer", "Requires 3+ years of experience in backend development."),
            ("Graduate Software Engineer", "Must have 2 years commercial experience."),
            ("Junior Developer", "1-2 years of professional experience required."),
            ("Software Engineer I", "At least two years of experience."),
        ]
        for title, desc in cases:
            r = classify_experience(title, desc)
            self.assertFalse(r["eligible"], f"{title} :: {desc} :: {r}")

    def test_unclear_is_kept(self):
        r = classify_experience("Software Engineer", "Build Python APIs and cloud services.")
        self.assertTrue(r["eligible"])
        self.assertEqual(r["entry_level"], "unclear")

    def test_graduation_warning(self):
        r = classify_experience("Security Engineer, New Grad", "Candidates graduating by Summer 2026 are eligible.")
        self.assertTrue(r["eligible"])
        self.assertTrue(r["eligibility_notes"])

    def test_board_label_ignored(self):
        r = classify_experience("Software Engineer", "We require 4 years of backend experience.")
        self.assertFalse(r["eligible"])


class SponsorshipTests(unittest.TestCase):
    def test_sponsorship(self):
        self.assertEqual(classify_sponsorship("We offer visa sponsorship for this role.")["sponsorship"], "Explicitly sponsors")
        self.assertEqual(classify_sponsorship("Unfortunately we are unable to sponsor visas.")["sponsorship"], "No sponsorship")
        self.assertEqual(classify_sponsorship("No sponsorship is available.")["sponsorship"], "No sponsorship")
        self.assertEqual(classify_sponsorship("You must have existing right to work in Ireland.")["sponsorship"], "Requires existing work authorisation")
        self.assertEqual(classify_sponsorship("Build Python services.")["sponsorship"], "Sponsorship possible or unclear")

    def test_not_fooled_by_negated_sponsor(self):
        r = classify_sponsorship("Visa sponsorship is not available for this position.")
        self.assertEqual(r["sponsorship"], "No sponsorship")


class MiscTests(unittest.TestCase):
    def test_salary(self):
        self.assertEqual(extract_salary("Salary: €45,000 - €55,000 per annum."), "€45,000 - €55,000 per annum")
        self.assertIsNone(extract_salary("Competitive salary."))

    def test_job_type(self):
        self.assertEqual(classify_job_type("Software Engineer Intern", "12 month internship"), "Internship")
        self.assertEqual(classify_job_type("Graduate Software Engineer", "Graduate programme"), "Graduate programme")
        self.assertEqual(classify_job_type("Software Engineer", "Full-time permanent role"), "Full-time")

    def test_normalization(self):
        self.assertEqual(norm_company("Dun & Bradstreet, Ltd."), "dun and bradstreet")
        self.assertEqual(norm_title("Associate Software Engineer (R-20349)"), "associate software engineer")
        self.assertEqual(norm_title("Software Engineer, New Grad - Dublin"), "software engineer new grad")


class UnknownDateAndArmTests(unittest.TestCase):
    def test_missing_date_is_unknown_and_never_new(self):
        job = {"posted_at": None, "posted_date": "Unknown", "posted_unknown": True, "entry_level": True,
               "exact_entry": True, "is_graduate": True, "match_score": 0.95, "status": "verified"}
        self.assertEqual(rank_tier(job), 5)
        self.assertFalse(is_strong_alert(job))
        dated = dict(job, posted_at="2026-12-23T10:00:00Z", posted_unknown=False, posted_date="2026-12-23")
        self.assertEqual(rank_tier(dated), 1)
        self.assertEqual(sort_newest([job, dated])[0], dated)

    def test_exp004_query_arms(self):
        with open(os.path.join(ROOT, "data", "queries.json"), encoding="utf-8") as f:
            queries = json.load(f)["queries"]
        exp = [q for q in queries if q.get("experiment") == "exp-004"]
        arm_a = [q for q in exp if str(q.get("arm")).upper() == "A"]
        arm_b = [q for q in exp if str(q.get("arm")).upper() == "B"]
        self.assertEqual(len(arm_a), 1)
        self.assertEqual(len(arm_b), 2)
        for site in ("greenhouse.io", "jobs.lever.co", "jobs.ashbyhq.com", "smartrecruiters.com", "workable.com"):
            self.assertIn(site, arm_a[0]["query"])
        self.assertIn("Dublin", arm_b[0]["query"])
        regional = arm_b[1]["query"]
        for city in ("Galway", "Cork", "Limerick", "Waterford"):
            self.assertIn(city, regional)

    def test_seed_import_maps_fields(self):
        seed = {"vacancies": {"X::1": {
            "company": "X", "title": "Graduate Software Engineer", "location": "Dublin, Ireland",
            "url": "https://example.com/jobs/1", "platform": "greenhouse",
            "first_detected": "2026-12-19 01:56", "last_checked": "2026-12-24 02:00",
            "application_status": "unknown"}}}
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
            json.dump(seed, f)
            path = f.name
        try:
            db = {}
            stats = import_seed(db, path)
            self.assertEqual(stats["imported"], 1)
            self.assertEqual(stats["duplicates_skipped"], 0)
            self.assertEqual(db["seed"]["count"], 1)
            self.assertEqual(stats["source_values"], {"greenhouse": 1})
            self.assertEqual(stats["status_values"], {"unknown": 1})
            self.assertEqual(len(db["seed"]["urls"]), 1)
            self.assertIn("https://example.com/jobs/1", db["seed"]["urls"])
            again = import_seed(db, path)
            self.assertEqual(again["imported"], 0)
            self.assertEqual(again["duplicates_skipped"], 1)
            self.assertEqual(db["seed"]["count"], 1)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
