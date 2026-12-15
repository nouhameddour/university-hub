
import json
import os
import argparse
from pathlib import Path
from datetime import datetime, timezone
from html import escape

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
PUBLIC_DIR = BASE_DIR / "public"

APP_VERSION = "1.0.0"
APP_NAME = "University Hub"


def load_data(filename):
    file_path = DATA_DIR / filename
    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def generate_html(env_name, commit_sha):
    students = load_data("students.json")
    courses = load_data("courses.json")
    teachers = load_data("teachers.json")

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )

    student_rows = "".join(
        f"<tr><td>{s['id']}</td><td>{escape(str(s['name']))}</td>"
        f"<td>{escape(str(s['email']))}</td>"
        f"<td>{escape(str(s['department']))}</td>"
        f"<td>{escape(str(s['year']))}</td></tr>"
        for s in students
    )

    course_rows = "".join(
        f"<tr><td>{c['id']}</td><td>{escape(str(c['name']))}</td>"
        f"<td>{escape(str(c['teacher']))}</td>"
        f"<td>{c['credits']}</td></tr>"
        for c in courses
    )

    teacher_rows = "".join(
        f"<tr><td>{t['id']}</td><td>{escape(str(t['name']))}</td>"
        f"<td>{escape(str(t['speciality']))}</td>"
        f"<td>{escape(str(t['email']))}</td></tr>"
        for t in teachers
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{APP_NAME} - {escape(env_name)}</title>
<style>
* {{ box-sizing: border-box; }}
body {{
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f1f5f9;
    color: #1e293b;
}}
header {{
    background: #172554;
    color: white;
    padding: 30px 7%;
}}
header h1 {{ margin: 0; font-size: 30px; }}
header p {{ color: #bfdbfe; }}
.badge {{
    background: #059669;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 13px;
}}
main {{ max-width: 1150px; margin: 30px auto; padding: 0 20px; }}
.stats {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 20px;
}}
.stat, .section {{
    background: white;
    padding: 22px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(0,0,0,.05);
}}
.stat h2 {{ font-size: 32px; color: #2563eb; margin: 10px 0; }}
.section {{ margin-top: 25px; overflow-x: auto; }}
.section h2 {{ color: #172554; }}
table {{ width: 100%; border-collapse: collapse; min-width: 550px; }}
th, td {{ padding: 13px; text-align: left; border-bottom: 1px solid #e2e8f0; }}
th {{ background: #eff6ff; color: #1e40af; }}
footer {{
    text-align: center;
    padding: 25px;
    color: #64748b;
    font-size: 13px;
}}
</style>
</head>
<body>
<header>
    <span class="badge">Environment: {escape(env_name.upper())}</span>
    <h1>🎓 University Hub</h1>
    <p>University Management Dashboard</p>
</header>
<main>
    <div class="stats">
        <div class="stat"><p>Total Students</p><h2>{len(students)}</h2></div>
        <div class="stat"><p>Total Courses</p><h2>{len(courses)}</h2></div>
        <div class="stat"><p>Total Teachers</p><h2>{len(teachers)}</h2></div>
    </div>

    <div class="section">
        <h2>👨‍🎓 Students</h2>
        <table>
            <tr><th>ID</th><th>Name</th><th>Email</th><th>Department</th><th>Year</th></tr>
            {student_rows}
        </table>
    </div>

    <div class="section">
        <h2>📚 Courses</h2>
        <table>
            <tr><th>ID</th><th>Course</th><th>Teacher</th><th>Credits</th></tr>
            {course_rows}
        </table>
    </div>

    <div class="section">
        <h2>👩‍🏫 Teachers</h2>
        <table>
            <tr><th>ID</th><th>Name</th><th>Speciality</th><th>Email</th></tr>
            {teacher_rows}
        </table>
    </div>

    <div class="section">
        <h2>Release Information</h2>
        <p><strong>App Version:</strong> {APP_VERSION}</p>
        <p><strong>Commit SHA:</strong> {escape(commit_sha)}</p>
        <p><strong>Generated At:</strong> {timestamp}</p>
    </div>
</main>
<footer>University Hub - Progressive Release Project</footer>
</body>
</html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default=os.getenv("DEPLOY_ENV", "local"))
    parser.add_argument("--sha", default=os.getenv("GITHUB_SHA", "0000000"))
    args = parser.parse_args()

    PUBLIC_DIR.mkdir(exist_ok=True)

    html_content = generate_html(args.env, args.sha)
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")

    print("University Hub generated successfully!")
    print("Students:", len(load_data("students.json")))
    print("Courses:", len(load_data("courses.json")))
    print("Teachers:", len(load_data("teachers.json")))
    print("Environment:", args.env)
    print("Website: public/index.html")
