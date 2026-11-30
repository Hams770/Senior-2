"""Fill the platform with realistic demo data for the presentation and the demo video.

Server must be running (uvicorn app.main:app) with an admin account. Creates one HR account, three published jobs
and nine fictional applicants with generated CVs (no real personal data), so every screen has content:
CVs parsed with fit predictions, assessments taken, scores, an HR decision, and feedback waiting for approval.
Run it once on a fresh database:

    python evaluation/demo/seed_demo.py --admin admin@hiremind.test --password 'AdminPass123'

Then sign in as HR with the account it prints. With ANTHROPIC_API_KEY set on the server the feedback draft is
written by Claude, otherwise by the built-in template.
"""
import argparse
import io
import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "backend" / "tests"))
from cvfiles import make_docx, make_pdf  # noqa: E402

HR = ("hr@hiremind.demo", "DemoHR2026!", "Huda Al-Harbi")
CANDIDATE_PASSWORD = "Candidate2026!"

JOBS = [
    {"title": "Data Analyst", "level": "Junior",
     "description": "Turn sales and customer data into weekly reports and dashboards for store managers. "
                    "You will clean data with SQL, automate reports in Python and present findings to the team.",
     "required_skills": ["sql", "python", "power bi", "excel"]},
    {"title": "Junior Python Developer", "level": "Junior",
     "description": "Build and maintain REST APIs for our internal tools. You will write Python services, "
                    "design database tables, write tests and review code with the team using Git.",
     "required_skills": ["python", "sql", "git", "rest api"]},
    {"title": "HR Coordinator", "level": "Entry",
     "description": "Coordinate interviews, keep candidate records up to date and prepare monthly hiring reports. "
                    "Strong communication and organisation, with good Excel skills.",
     "required_skills": ["excel", "communication", "recruitment"]},
]

MCQ = {"title": "SQL basics", "skill": "sql", "type": "mcq", "time_limit_min": 10, "questions": [
    {"text": "Which clause filters groups after GROUP BY?", "options": ["WHERE", "HAVING", "ORDER BY"], "answer": 1},
    {"text": "Which join keeps every row of the left table?", "options": ["INNER JOIN", "LEFT JOIN"], "answer": 1},
    {"text": "Which function counts rows?", "options": ["SUM()", "COUNT()", "AVG()"], "answer": 1}]}


def cv(name, email, summary, experience, education, skills, extra=()):
    return [name, f"Jeddah, Saudi Arabia | {email}", "Summary", summary, "Experience", *experience,
            "Education", education, "Skills", skills, *extra]


# (job index, name, CV lines, file type, MCQ answers or None, HR ratings or None, decision or None)
APPLICANTS = [
    (0, "Reem Al-Ghamdi", cv("Reem Al-Ghamdi", "reem.g@example.com",
        "Data analyst with three years of experience building dashboards and automating reports.",
        ["Data Analyst, Retail Co. (2022 - present)",
         "Built Power BI dashboards used by 40 store managers every week.",
         "Wrote SQL queries in PostgreSQL to clean and join sales data; automated reports with Python and pandas."],
        "BSc Computer Science, 2022", "SQL, Python, Power BI, Excel, Git, pandas",
        ["Projects", "Customer churn prediction with scikit-learn."]), "pdf", [1, 1, 1], {"exp": 85, "edu": 80, "soft": 85},
     ("advance", "Strong SQL and Power BI evidence, full marks in the SQL assessment.")),
    (0, "Faisal Al-Otaibi", cv("Faisal Al-Otaibi", "faisal.o@example.com",
        "Business graduate moving into data analysis.",
        ["Sales Coordinator, Trading Co. (2023 - present)", "Prepared monthly sales summaries in Excel."],
        "BSc Business Administration, 2023", "Excel, SQL basics, presentation skills"),
     "docx", [1, 0, 1], {"exp": 55, "edu": 65, "soft": 75}, None),
    (0, "Lina Hassan", cv("Lina Hassan", "lina.h@example.com",
        "Recent graduate interested in design and social media.",
        ["Marketing Intern, Agency (2024)", "Created social media posts and content calendars."],
        "BA Graphic Design, 2024", "Photoshop, Canva, Instagram marketing"), "pdf", [0, 0, 0], None, None),
    (1, "Omar Al-Zahrani", cv("Omar Al-Zahrani", "omar.z@example.com",
        "Backend developer with two years of Python experience building REST APIs.",
        ["Python Developer, Software House (2023 - present)",
         "Built REST APIs with FastAPI and PostgreSQL; wrote pytest tests and used Git for code review.",
         "Designed database tables and SQL migrations for three internal tools."],
        "BSc Software Engineering, 2023", "Python, FastAPI, Django, SQL, PostgreSQL, Git, Docker, REST API"),
     "docx", None, {"exp": 80, "edu": 75, "soft": 70}, None),
    (1, "Noura Al-Qahtani", cv("Noura Al-Qahtani", "noura.q@example.com",
        "Computer science graduate with internship experience in web development.",
        ["Software Intern, Bank (2024)", "Fixed bugs in a Java web application and wrote unit tests."],
        "BSc Computer Science, 2024", "Java, Python, HTML, CSS, Git"), "pdf", None, None, None),
    (1, "Khalid Al-Shehri", cv("Khalid Al-Shehri", "khalid.s@example.com",
        "IT support specialist looking for a developer role.",
        ["IT Support, Hospital (2021 - present)", "Installed software and solved network problems for staff."],
        "Diploma in Information Technology, 2021", "Windows, networking, customer service"), "docx", None, None, None),
    (2, "Sarah Al-Mutairi", cv("Sarah Al-Mutairi", "sarah.m@example.com",
        "HR assistant with experience in recruitment and interview scheduling.",
        ["HR Assistant, Clinic Group (2022 - present)",
         "Scheduled 30 interviews a month and kept candidate records in Excel.",
         "Prepared monthly recruitment reports for the HR manager."],
        "BA Human Resource Management, 2022", "Recruitment, Excel, communication, onboarding"), "pdf", None, None, None),
    (2, "Abdullah Al-Harthi", cv("Abdullah Al-Harthi", "abdullah.h@example.com",
        "Customer service professional with strong communication skills.",
        ["Customer Service Agent, Telecom (2021 - present)", "Handled customer calls and kept records up to date."],
        "BA English Literature, 2020", "Communication, Microsoft Office, Arabic and English"), "docx", None, None, None),
    (2, "Maha Al-Dosari", cv("Maha Al-Dosari", "maha.d@example.com",
        "Graduate in psychology interested in people operations.",
        ["Volunteer, University Events (2023)", "Organised student events and registration."],
        "BSc Psychology, 2024", "Organisation, teamwork, Excel"), "pdf", None, None, None),
]


def login(c, email, pw):
    r = c.post("/api/auth/login", data={"username": email, "password": pw})
    r.raise_for_status()
    return {"Authorization": "Bearer " + r.json()["access_token"]}


def seed(c: httpx.Client, admin: dict) -> dict:
    r = c.post("/api/auth/staff", headers=admin, json={"email": HR[0], "password": HR[1], "full_name": HR[2], "role": "hr"})
    if r.status_code == 409:
        raise SystemExit("Demo data already exists (the HR account is taken); run this once on a fresh database.")
    r.raise_for_status()
    hr = login(c, HR[0], HR[1])
    jobs, mcqs = [], {}
    for spec in JOBS:
        jid = c.post("/api/jobs", headers=hr, json=spec).json()["id"]
        c.post(f"/api/jobs/{jid}/publish", headers=hr).raise_for_status()
        jobs.append(jid)
    mcqs[0] = c.post(f"/api/jobs/{jobs[0]}/assessments", headers=hr, json=MCQ).json()["id"]
    done = {"applications": 0, "assessments": 0, "decisions": 0, "feedback": 0}
    for j, name, lines, kind, answers, ratings, decision in APPLICANTS:
        email = lines[1].split("| ")[1]
        c.post("/api/auth/register", json={"email": email, "password": CANDIDATE_PASSWORD, "full_name": name})
        h = login(c, email, CANDIDATE_PASSWORD)
        data = make_pdf(lines) if kind == "pdf" else make_docx(lines)
        r = c.post(f"/api/jobs/{jobs[j]}/applications", headers=h,
                   files={"cv": (f"{name.split()[0].lower()}_cv.{kind}", io.BytesIO(data))})
        r.raise_for_status()
        app_id = r.json()["id"]
        done["applications"] += 1
        if answers is not None:
            tid = c.post(f"/api/applications/{app_id}/assessments", headers=hr, json={"assessment_ids": [mcqs[j]]}).json()[0]["id"]
            c.post(f"/api/attempts/{tid}/start", headers=h).raise_for_status()
            c.post(f"/api/attempts/{tid}/submit", headers=h, json={"answers": answers}).raise_for_status()
            done["assessments"] += 1
        if ratings:
            c.put(f"/api/applications/{app_id}/ratings", headers=hr, json=ratings).raise_for_status()
        if ratings or answers is not None:
            c.post(f"/api/applications/{app_id}/evaluate", headers=hr).raise_for_status()
        if decision:
            c.post(f"/api/applications/{app_id}/decision", headers=hr,
                   json={"outcome": decision[0], "reason": decision[1]}).raise_for_status()
            done["decisions"] += 1
            c.post(f"/api/applications/{app_id}/feedback", headers=hr).raise_for_status()
            done["feedback"] += 1
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8000")
    ap.add_argument("--admin", required=True)
    ap.add_argument("--password", required=True)
    a = ap.parse_args()
    with httpx.Client(base_url=a.base, timeout=120) as c:
        done = seed(c, login(c, a.admin, a.password))
    print(f"Demo data ready: 3 published jobs, {done['applications']} applicants, {done['assessments']} SQL assessments "
          f"taken, {done['decisions']} HR decision, {done['feedback']} feedback draft waiting for approval.")
    print(f"Sign in as HR: {HR[0]} / {HR[1]}")
    print(f"Each candidate can sign in with their CV email and {CANDIDATE_PASSWORD}")


if __name__ == "__main__":
    main()
