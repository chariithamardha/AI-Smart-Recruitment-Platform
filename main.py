from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
import sqlite3

app = FastAPI()


# Create database and table
def create_database():
    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            skills TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


create_database()
# Add new candidate profile fields to existing database
def upgrade_candidate_table():
    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    columns = [
        ("education", "TEXT"),
        ("college", "TEXT"),
        ("graduation_year", "TEXT"),
        ("projects", "TEXT"),
        ("experience", "TEXT"),
        ("certifications", "TEXT")
    ]

    for column_name, column_type in columns:
        try:
            cursor.execute(
                f"ALTER TABLE candidates ADD COLUMN {column_name} {column_type}"
            )
        except sqlite3.OperationalError:
            pass

    connection.commit()
    connection.close()


upgrade_candidate_table()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>

    <head>

        <title>AI Smart Recruitment Platform</title>

        <style>

            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
            }

            body {
                background: #f4f7fb;
                color: #1f2937;
            }

            /* NAVIGATION */

            nav {
                background: #172554;
                padding: 18px 45px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                position: sticky;
                top: 0;
                z-index: 100;
            }

            nav h2 {
                color: white;
            }

            nav div {
                display: flex;
                gap: 25px;
                align-items: center;
            }

            nav a {
                color: white;
                text-decoration: none;
                font-size: 14px;
                font-weight: bold;
            }

            nav a:hover {
                color: #bfdbfe;
            }

            /* HERO */

            .hero {
                background: #172554;
                color: white;
                padding: 75px 30px;
                text-align: center;
            }

            .hero h1 {
                font-size: 44px;
                margin-bottom: 18px;
            }

            .hero p {
                font-size: 18px;
                max-width: 750px;
                margin: auto;
                line-height: 1.6;
                opacity: 0.9;
            }

            /* MAIN CONTAINER */

            .container {
                max-width: 1000px;
                margin: 45px auto;
                padding: 0 20px;
            }

            /* QUICK ACTIONS */

            .quick-title {
                text-align: center;
                margin-bottom: 25px;
            }

            .quick-actions {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 18px;
                margin-bottom: 45px;
            }

            .action-card {
                background: white;
                padding: 25px 15px;
                border-radius: 14px;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
                transition: transform 0.2s;
            }

            .action-card:hover {
                transform: translateY(-4px);
            }

            .action-icon {
                font-size: 35px;
                margin-bottom: 12px;
            }

            .action-card h3 {
                margin-bottom: 8px;
            }

            .action-card p {
                color: #6b7280;
                font-size: 13px;
                margin-bottom: 15px;
            }

            .action-card a {
                display: inline-block;
                background: #2563eb;
                color: white;
                text-decoration: none;
                padding: 9px 15px;
                border-radius: 7px;
                font-size: 13px;
            }

            /* CANDIDATE FORM */

            .card {
                background: white;
                padding: 35px;
                border-radius: 16px;
                box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
            }

            .card h2 {
                margin-bottom: 10px;
            }

            .card-subtitle {
                color: #6b7280;
                margin-bottom: 25px;
            }

            .form-group {
                margin-bottom: 18px;
            }

            label {
                display: block;
                font-weight: bold;
                margin-bottom: 7px;
            }

            input,
            textarea {
                width: 100%;
                padding: 12px;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                font-size: 14px;
            }

            input:focus,
            textarea:focus {
                outline: none;
                border-color: #2563eb;
            }

            textarea {
                resize: vertical;
            }

            button {
                width: 100%;
                padding: 14px;
                border: none;
                border-radius: 8px;
                background: #2563eb;
                color: white;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }

            button:hover {
                background: #1d4ed8;
            }

            /* FOOTER */

            footer {
                text-align: center;
                padding: 35px;
                color: #6b7280;
                margin-top: 30px;
            }

            /* MOBILE */

            @media (max-width: 850px) {

                nav {
                    padding: 15px 20px;
                }

                nav div {
                    gap: 10px;
                }

                nav a {
                    font-size: 12px;
                }

                .quick-actions {
                    grid-template-columns: repeat(2, 1fr);
                }

                .hero h1 {
                    font-size: 32px;
                }

            }

            @media (max-width: 550px) {

                nav {
                    flex-direction: column;
                    gap: 15px;
                }

                nav div {
                    flex-wrap: wrap;
                    justify-content: center;
                }

                .quick-actions {
                    grid-template-columns: 1fr;
                }

            }

        </style>

    </head>


    <body>


        <!-- NAVIGATION BAR -->

        <nav>

            <h2>🤖 AI Recruit</h2>

            <div>

                <a href="/">
                    🏠 Home
                </a>

                <a href="/candidates">
                    👥 Candidates
                </a>

                <a href="/jobs">
                    💼 Jobs
                </a>

                <a href="/apply">
                    📝 Apply
                </a>

                <a href="/match">
                    🎯 Matches
                </a>

                <a href="/dashboard">
                    📊 Dashboard
                </a>

            </div>

        </nav>


        <!-- HERO SECTION -->

        <section class="hero">

            <h1>
                AI Smart Recruitment Platform
            </h1>

            <p>
                Connect talented candidates with the right
                opportunities using intelligent skill matching.
            </p>

        </section>


        <div class="container">


            <!-- QUICK ACTIONS -->

            <h2 class="quick-title">
                🚀 Recruitment Tools
            </h2>


            <div class="quick-actions">


                <div class="action-card">

                    <div class="action-icon">
                        👥
                    </div>

                    <h3>
                        Candidates
                    </h3>

                    <p>
                        View registered candidate profiles.
                    </p>

                    <a href="/candidates">
                        View Candidates
                    </a>

                </div>


                <div class="action-card">

                    <div class="action-icon">
                        💼
                    </div>

                    <h3>
                        Jobs
                    </h3>

                    <p>
                        Post and manage job opportunities.
                    </p>

                    <a href="/jobs">
                        Manage Jobs
                    </a>

                </div>


                <div class="action-card">

                    <div class="action-icon">
                        📝
                    </div>

                    <h3>
                        Apply
                    </h3>

                    <p>
                        Submit a candidate application.
                    </p>

                    <a href="/apply">
                        Apply for Job
                    </a>

                </div>


                <div class="action-card">

                    <div class="action-icon">
                        📊
                    </div>

                    <h3>
                        Dashboard
                    </h3>

                    <p>
                        Monitor recruitment activity.
                    </p>

                    <a href="/dashboard">
                        Open Dashboard
                    </a>

                </div>


            </div>


            <!-- CANDIDATE REGISTRATION -->

            <div class="card">

                <h2>
                    👤 Create Candidate Profile
                </h2>

                <p class="card-subtitle">
                    Register a candidate with their education,
                    skills, projects and experience.
                </p>


                <form action="/register" method="post">


                    <div class="form-group">

                        <label>
                            Full Name
                        </label>

                        <input
                            type="text"
                            name="name"
                            placeholder="Enter your full name"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            Email
                        </label>

                        <input
                            type="email"
                            name="email"
                            placeholder="Enter your email"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            Education
                        </label>

                        <input
                            type="text"
                            name="education"
                            placeholder="B.Tech AI/ML"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            College
                        </label>

                        <input
                            type="text"
                            name="college"
                            placeholder="Enter your college"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            Graduation Year
                        </label>

                        <input
                            type="text"
                            name="graduation_year"
                            placeholder="2029"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            Skills
                        </label>

                        <input
                            type="text"
                            name="skills"
                            placeholder="Python, AI, SQL, Machine Learning"
                            required
                        >

                    </div>


                    <div class="form-group">

                        <label>
                            Projects
                        </label>

                        <textarea
                            name="projects"
                            rows="4"
                            placeholder="Describe your projects"
                        ></textarea>

                    </div>


                    <div class="form-group">

                        <label>
                            Experience
                        </label>

                        <textarea
                            name="experience"
                            rows="4"
                            placeholder="Internships or work experience"
                        ></textarea>

                    </div>


                    <div class="form-group">

                        <label>
                            Certifications
                        </label>

                        <textarea
                            name="certifications"
                            rows="3"
                            placeholder="Python, AWS, Google Cloud, etc."
                        ></textarea>

                    </div>


                    <button type="submit">
                        🚀 Register Candidate
                    </button>


                </form>

            </div>


        </div>


        <footer>

            🤖 AI Smart Recruitment Platform
            <br><br>
            College Project • Intelligent Candidate Matching System

        </footer>


    </body>

    </html>
    """        

@app.post("/register", response_class=HTMLResponse)
def register_candidate(
    name: str = Form(...),
    email: str = Form(...),
    education: str = Form(...),
    college: str = Form(...),
    graduation_year: str = Form(...),
    skills: str = Form(...),
    projects: str = Form(""),
    experience: str = Form(""),
    certifications: str = Form("")
):

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO candidates
        (name, email, education, college, graduation_year,
         skills, projects, experience, certifications)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        email,
        education,
        college,
        graduation_year,
        skills,
        projects,
        experience,
        certifications
    ))

    connection.commit()
    connection.close()

    return f"""
    <html>

    <body>

        <h1>✅ Candidate Registered Successfully!</h1>

        <h2>Candidate Profile</h2>

        <p><b>Name:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Education:</b> {education}</p>
        <p><b>College:</b> {college}</p>
        <p><b>Graduation Year:</b> {graduation_year}</p>
        <p><b>Skills:</b> {skills}</p>
        <p><b>Projects:</b> {projects}</p>
        <p><b>Experience:</b> {experience}</p>
        <p><b>Certifications:</b> {certifications}</p>

        <p>💾 Profile saved successfully.</p>

        <br>

        <a href="/">Register another candidate</a>

    </body>

    </html>
    """
@app.get("/candidates", response_class=HTMLResponse)
def view_candidates():

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email, education, college,
               graduation_year, skills, projects,
               experience, certifications
        FROM candidates
    """)

    candidates = cursor.fetchall()

    connection.close()

    rows = ""

    for candidate in candidates:

        rows += f"""
        <tr>

            <td>{candidate[0]}</td>

            <td>
                <b>{candidate[1]}</b>
            </td>

            <td>{candidate[2]}</td>

            <td>{candidate[3]}</td>

            <td>{candidate[4]}</td>

            <td>{candidate[5]}</td>

            <td>
                <span class="skills">
                    {candidate[6]}
                </span>
            </td>

            <td>{candidate[7]}</td>

            <td>{candidate[8]}</td>

            <td>{candidate[9]}</td>

        </tr>
        """


    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>Candidate Profiles</title>

        <style>

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                color: #1f2937;
            }}

            .header {{
                background: #1f2937;
                color: white;
                padding: 25px 45px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}

            .header h1 {{
                margin: 0;
            }}

            .home {{
                color: white;
                text-decoration: none;
                background: #2563eb;
                padding: 10px 18px;
                border-radius: 8px;
            }}

            .container {{
                padding: 35px 45px;
            }}

            .intro {{
                color: #6b7280;
                margin-bottom: 25px;
            }}

            .table-card {{
                background: white;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 4px 15px #ddd;
                overflow-x: auto;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                min-width: 1100px;
            }}

            th {{
                background: #f1f5f9;
                padding: 14px;
                text-align: left;
                white-space: nowrap;
            }}

            td {{
                padding: 14px;
                border-bottom: 1px solid #eee;
                vertical-align: top;
            }}

            tr:hover {{
                background: #f8fafc;
            }}

            .skills {{
                display: inline-block;
                background: #dbeafe;
                color: #1d4ed8;
                padding: 6px 10px;
                border-radius: 15px;
            }}

            .buttons {{
                margin-top: 25px;
            }}

            .button {{
                display: inline-block;
                padding: 12px 20px;
                background: #2563eb;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                margin-right: 10px;
            }}

            .match-button {{
                background: #16a34a;
            }}

        </style>

    </head>


    <body>

        <div class="header">

            <h1>👥 Candidate Profiles</h1>

            <a class="home" href="/">
                🏠 Home
            </a>

        </div>


        <div class="container">

            <h2>Candidate Database</h2>

            <p class="intro">
                View registered candidates and their professional information.
            </p>


            <div class="table-card">

                <table>

                    <tr>

                        <th>ID</th>

                        <th>Name</th>

                        <th>Email</th>

                        <th>Education</th>

                        <th>College</th>

                        <th>Graduation Year</th>

                        <th>Skills</th>

                        <th>Projects</th>

                        <th>Experience</th>

                        <th>Certifications</th>

                    </tr>

                    {rows}

                </table>

            </div>


            <div class="buttons">

                <a
                    class="button"
                    href="/"
                >
                    ➕ Register Another Candidate
                </a>

                <a
                    class="button match-button"
                    href="/match"
                >
                    🎯 View Candidate Matches
                </a>

            </div>

        </div>

    </body>

    </html>
    """


@app.get("/jobs", response_class=HTMLResponse)
def jobs_page():

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            skills TEXT NOT NULL
        )
    """)

    cursor.execute("""
        SELECT id, title, company, skills
        FROM jobs
        ORDER BY id DESC
    """)

    jobs = cursor.fetchall()

    connection.commit()
    connection.close()

    job_rows = ""

    for job in jobs:

        job_rows += f"""
        <div class="job-card">

            <div class="job-top">

                <div>
                    <h3>💼 {job[1]}</h3>
                    <p class="company">🏢 {job[2]}</p>
                </div>

                <span class="job-id">
                    Job ID: {job[0]}
                </span>

            </div>

            <div class="skills">
                🧠 Required Skills:
                <span>{job[3]}</span>
            </div>

        </div>
        """

    if not job_rows:

        job_rows = """
        <div class="empty">
            <h3>📭 No jobs posted yet</h3>
            <p>Post your first job using the form above.</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>Jobs - AI Recruitment Platform</title>

        <style>

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                color: #1f2937;
            }}

            .header {{
                background: #1f2937;
                color: white;
                padding: 22px 45px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}

            .header h1 {{
                margin: 0;
            }}

            .home {{
                color: white;
                text-decoration: none;
                background: #2563eb;
                padding: 10px 18px;
                border-radius: 8px;
            }}

            .container {{
                max-width: 900px;
                margin: 40px auto;
                padding: 0 20px;
            }}

            .form-card {{
                background: white;
                padding: 35px;
                border-radius: 18px;
                box-shadow: 0 5px 20px #ddd;
                margin-bottom: 40px;
            }}

            .form-card h2 {{
                margin-top: 0;
            }}

            .subtitle {{
                color: #6b7280;
                margin-bottom: 25px;
            }}

            label {{
                font-weight: bold;
                display: block;
                margin-bottom: 8px;
            }}

            input {{
                width: 100%;
                padding: 13px;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                box-sizing: border-box;
                margin-bottom: 20px;
                font-size: 15px;
            }}

            input:focus {{
                outline: none;
                border-color: #2563eb;
            }}

            button {{
                width: 100%;
                padding: 14px;
                border: none;
                border-radius: 8px;
                background: #2563eb;
                color: white;
                font-size: 16px;
                cursor: pointer;
            }}

            button:hover {{
                background: #1d4ed8;
            }}

            .section-title {{
                margin-bottom: 20px;
            }}

            .job-card {{
                background: white;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 4px 15px #ddd;
                margin-bottom: 18px;
            }}

            .job-top {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 20px;
            }}

            .job-card h3 {{
                margin: 0 0 8px 0;
                font-size: 20px;
            }}

            .company {{
                margin: 0;
                color: #6b7280;
            }}

            .job-id {{
                background: #f1f5f9;
                padding: 7px 12px;
                border-radius: 15px;
                font-size: 13px;
                white-space: nowrap;
            }}

            .skills {{
                margin-top: 20px;
                background: #eff6ff;
                color: #1d4ed8;
                padding: 12px;
                border-radius: 8px;
            }}

            .skills span {{
                font-weight: bold;
            }}

            .empty {{
                background: white;
                padding: 40px;
                text-align: center;
                border-radius: 15px;
                box-shadow: 0 4px 15px #ddd;
            }}

            .links {{
                text-align: center;
                margin-top: 30px;
            }}

            .links a {{
                color: #2563eb;
                text-decoration: none;
                margin: 0 10px;
            }}

        </style>

    </head>


    <body>

        <div class="header">

            <h1>🚀 AI Recruitment Platform</h1>

            <a class="home" href="/">
                🏠 Home
            </a>

        </div>


        <div class="container">


            <div class="form-card">

                <h2>💼 Post a New Job</h2>

                <p class="subtitle">
                    Add a job opportunity and specify the skills required.
                </p>


                <form action="/add-job" method="post">


                    <label>
                        💼 Job Title
                    </label>

                    <input
                        type="text"
                        name="title"
                        placeholder="AI/ML Intern"
                        required
                    >


                    <label>
                        🏢 Company
                    </label>

                    <input
                        type="text"
                        name="company"
                        placeholder="ABC Technologies"
                        required
                    >


                    <label>
                        🧠 Required Skills
                    </label>

                    <input
                        type="text"
                        name="skills"
                        placeholder="Python, AI, Machine Learning"
                        required
                    >


                    <button type="submit">
                        🚀 Post Job
                    </button>

                </form>

            </div>


            <h2 class="section-title">
                📋 Available Jobs
            </h2>


            {job_rows}


            <div class="links">

                <a href="/">
                    🏠 Home
                </a>

                <a href="/candidates">
                    👥 Candidates
                </a>

                <a href="/match">
                    🎯 Candidate Matches
                </a>

                <a href="/dashboard">
                    📊 Dashboard
                </a>

            </div>


        </div>

    </body>

    </html>
    """
@app.post("/add-job", response_class=HTMLResponse)
def add_job(
    title: str = Form(...),
    company: str = Form(...),
    skills: str = Form(...)
):

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            skills TEXT NOT NULL
        )
    """)

    cursor.execute(
        "INSERT INTO jobs (title, company, skills) VALUES (?, ?, ?)",
        (title, company, skills)
    )

    connection.commit()
    connection.close()

    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>Job Posted</title>

        <style>

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
            }}

            .header {{
                background: #1f2937;
                color: white;
                padding: 25px 45px;
            }}

            .container {{
                max-width: 700px;
                margin: 60px auto;
                padding: 0 20px;
            }}

            .success-card {{
                background: white;
                padding: 40px;
                border-radius: 18px;
                box-shadow: 0 5px 20px #ddd;
                text-align: center;
            }}

            .success-icon {{
                font-size: 55px;
            }}

            .job-info {{
                margin-top: 30px;
                text-align: left;
                background: #f8fafc;
                padding: 20px;
                border-radius: 12px;
            }}

            .job-info p {{
                margin: 14px 0;
            }}

            .label {{
                font-weight: bold;
                color: #374151;
            }}

            .button {{
                display: inline-block;
                margin-top: 25px;
                padding: 12px 22px;
                background: #2563eb;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            }}

            .secondary {{
                background: #16a34a;
            }}

        </style>

    </head>


    <body>

        <div class="header">

            <h1>🚀 AI Recruitment Platform</h1>

        </div>


        <div class="container">

            <div class="success-card">

                <div class="success-icon">
                    ✅
                </div>

                <h1>Job Posted Successfully!</h1>

                <p>
                    The job has been added to your recruitment system.
                </p>


                <div class="job-info">

                    <p>
                        <span class="label">💼 Job Title:</span>
                        {title}
                    </p>

                    <p>
                        <span class="label">🏢 Company:</span>
                        {company}
                    </p>

                    <p>
                        <span class="label">🧠 Required Skills:</span>
                        {skills}
                    </p>

                </div>


                <a
                    class="button"
                    href="/jobs"
                >
                    💼 View Jobs
                </a>


                <a
                    class="button secondary"
                    href="/"
                >
                    🏠 Home
                </a>

            </div>

        </div>

    </body>

    </html>
    """
   
@app.get("/match", response_class=HTMLResponse)
def match_candidates():

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("SELECT id, name, email, skills FROM candidates")
    candidates = cursor.fetchall()

    cursor.execute("SELECT id, title, company, skills FROM jobs")
    jobs = cursor.fetchall()

    connection.close()

    skill_aliases = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "js": "javascript",
        "reactjs": "react",
        "nodejs": "node",
        "py": "python"
    }

    def normalize_skill(skill):
        skill = skill.strip().lower()
        return skill_aliases.get(skill, skill)

    # Store all matches before displaying them
    match_results = []

    for candidate in candidates:

        candidate_name = candidate[1]
        candidate_email = candidate[2]

        candidate_skills = [
            normalize_skill(skill)
            for skill in candidate[3].split(",")
        ]

        for job in jobs:

            job_title = job[1]
            company = job[2]

            job_skills = [
                normalize_skill(skill)
                for skill in job[3].split(",")
            ]

            matched_skills = []

            for skill in candidate_skills:

                if skill in job_skills:
                    matched_skills.append(skill)

            if len(job_skills) > 0:
                match_percentage = (
                    len(matched_skills) / len(job_skills)
                ) * 100
            else:
                match_percentage = 0

            match_results.append({
                "candidate": candidate_name,
                "email": candidate_email,
                "job": job_title,
                "company": company,
                "matched_skills": matched_skills,
                "score": match_percentage
            })

    # Highest score first
    match_results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    results = ""

    for result in match_results:

        results += f"""
        <tr>
            <td>{result["candidate"]}</td>
            <td>{result["email"]}</td>
            <td>{result["job"]}</td>
            <td>{result["company"]}</td>
            <td>{", ".join(result["matched_skills"])}</td>
            <td><b>{result["score"]:.1f}%</b></td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html>

    <head>
        <title>Smart Candidate Matching</title>
    </head>

    <body>

        <h1>🤖 Smart Candidate-Job Matching</h1>

        <p>
            Candidates are ranked from highest match
            score to lowest match score.
        </p>

        <table border="1" cellpadding="10">

            <tr>
                <th>Candidate</th>
                <th>Email</th>
                <th>Job</th>
                <th>Company</th>
                <th>Matched Skills</th>
                <th>Match Score</th>
            </tr>

            {results}

        </table>

        <br>

        <a href="/">Home</a>

    </body>

    </html>
    """
@app.get("/apply", response_class=HTMLResponse)
def apply_page():

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER,
            job_id INTEGER,
            status TEXT DEFAULT 'Applied'
        )
    """)

    connection.commit()
    connection.close()

    return """
    <!DOCTYPE html>
    <html>

    <head>
        <title>Apply for a Job</title>

        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                color: #1f2937;
            }

            .header {
                background: #1f2937;
                color: white;
                padding: 25px 45px;
            }

            .header h1 {
                margin: 0;
            }

            .container {
                max-width: 600px;
                margin: 50px auto;
                padding: 20px;
            }

            .card {
                background: white;
                padding: 40px;
                border-radius: 18px;
                box-shadow: 0 5px 20px #ddd;
            }

            .subtitle {
                color: #6b7280;
                margin-bottom: 30px;
            }

            label {
                font-weight: bold;
                display: block;
                margin-bottom: 8px;
            }

            input {
                width: 100%;
                padding: 13px;
                border: 1px solid #d1d5db;
                border-radius: 8px;
                box-sizing: border-box;
                margin-bottom: 22px;
                font-size: 15px;
            }

            button {
                width: 100%;
                padding: 14px;
                border: none;
                border-radius: 8px;
                background: #2563eb;
                color: white;
                font-size: 16px;
                cursor: pointer;
            }

            .links {
                text-align: center;
                margin-top: 25px;
            }

            .links a {
                color: #2563eb;
                text-decoration: none;
                margin: 0 10px;
            }
        </style>
    </head>

    <body>

        <div class="header">
            <h1>🚀 AI Recruitment Platform</h1>
        </div>

        <div class="container">

            <div class="card">

                <h2>📝 Apply for a Job</h2>

                <p class="subtitle">
                    Enter the candidate and job details to submit an application.
                </p>

                <form action="/apply-job" method="post">

                    <label>👤 Candidate ID</label>

                    <input
                        type="number"
                        name="candidate_id"
                        placeholder="Enter candidate ID"
                        required
                    >

                    <label>💼 Job ID</label>

                    <input
                        type="number"
                        name="job_id"
                        placeholder="Enter job ID"
                        required
                    >

                    <button type="submit">
                        🚀 Submit Application
                    </button>

                </form>

                <div class="links">

                    <a href="/">🏠 Home</a>

                    <a href="/dashboard">📊 Dashboard</a>

                </div>

            </div>

        </div>

    </body>

    </html>
    """


@app.post("/apply-job", response_class=HTMLResponse)
def apply_job(
    candidate_id: int = Form(...),
    job_id: int = Form(...)
):

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER,
            job_id INTEGER,
            status TEXT DEFAULT 'Applied'
        )
    """)

    cursor.execute("""
        INSERT INTO applications
        (candidate_id, job_id, status)
        VALUES (?, ?, 'Applied')
    """, (candidate_id, job_id))

    connection.commit()
    connection.close()

    return """
    <!DOCTYPE html>
    <html>

    <head>
        <title>Application Submitted</title>

        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
            }

            .header {
                background: #1f2937;
                color: white;
                padding: 25px 45px;
            }

            .container {
                max-width: 650px;
                margin: 70px auto;
                padding: 20px;
            }

            .card {
                background: white;
                padding: 45px;
                border-radius: 18px;
                box-shadow: 0 5px 20px #ddd;
                text-align: center;
            }

            .icon {
                font-size: 60px;
            }

            h1 {
                color: #16a34a;
            }

            p {
                color: #6b7280;
                font-size: 17px;
            }

            .button {
                display: inline-block;
                margin-top: 25px;
                padding: 12px 22px;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                background: #2563eb;
            }

            .dashboard {
                background: #16a34a;
                margin-left: 10px;
            }
        </style>
    </head>

    <body>

        <div class="header">
            <h1>🚀 AI Recruitment Platform</h1>
        </div>

        <div class="container">

            <div class="card">

                <div class="icon">✅</div>

                <h1>Application Submitted!</h1>

                <p>
                    Your application has been successfully submitted.
                </p>

                <p>
                    🎯 Your application will now be evaluated
                    using our candidate matching system.
                </p>

                <a class="button" href="/">
                    🏠 Home
                </a>

                <a class="button dashboard" href="/dashboard">
                    📊 Dashboard
                </a>

            </div>

        </div>

    </body>

    </html>
    """
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    # Count candidates
    cursor.execute("SELECT COUNT(*) FROM candidates")
    candidate_count = cursor.fetchone()[0]

    # Count jobs
    cursor.execute("SELECT COUNT(*) FROM jobs")
    job_count = cursor.fetchone()[0]

    # Count applications
    cursor.execute("SELECT COUNT(*) FROM applications")
    application_count = cursor.fetchone()[0]

    # Get applications
    cursor.execute("""
        SELECT applications.id,
               candidates.name,
               jobs.title,
               jobs.company,
               applications.status
        FROM applications
        JOIN candidates
        ON applications.candidate_id = candidates.id
        JOIN jobs
        ON applications.job_id = jobs.id
    """)

    applications = cursor.fetchall()

    connection.close()


    # ==========================================
    # CALCULATE TOP CANDIDATE MATCHES
    # ==========================================

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute("SELECT name, email, skills FROM candidates")
    candidates = cursor.fetchall()

    cursor.execute("SELECT title, company, skills FROM jobs")
    jobs = cursor.fetchall()

    connection.close()

    skill_aliases = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "js": "javascript",
        "reactjs": "react",
        "nodejs": "node",
        "py": "python"
    }

    top_matches = []

    for candidate in candidates:

        candidate_name = candidate[0]

        candidate_skills = [
            skill_aliases.get(
                skill.strip().lower(),
                skill.strip().lower()
            )
            for skill in candidate[2].split(",")
        ]

        for job in jobs:

            job_skills = [
                skill_aliases.get(
                    skill.strip().lower(),
                    skill.strip().lower()
                )
                for skill in job[2].split(",")
            ]

            matched_skills = [
                skill
                for skill in candidate_skills
                if skill in job_skills
            ]

            if len(job_skills) > 0:
                score = (
                    len(matched_skills) /
                    len(job_skills)
                ) * 100
            else:
                score = 0

            top_matches.append({
                "candidate": candidate_name,
                "job": job[0],
                "company": job[1],
                "score": score
            })


    # Highest match score first
    top_matches.sort(
        key=lambda x: x["score"],
        reverse=True
    )


    # Create application table rows
    rows = ""

    for application in applications:

     rows += f"""
    <tr>
        <td>{application[0]}</td>
        <td>{application[1]}</td>
        <td>{application[2]}</td>
        <td>{application[3]}</td>
        <td>{application[4]}</td>

        <td>

    <a href="/shortlist/{application[0]}"
       style="
       background:#16a34a;
       color:white;
       padding:8px 12px;
       text-decoration:none;
       border-radius:6px;
       ">
       ⭐ Shortlist
    </a>

    <a href="/reject/{application[0]}"
       style="
       background:#dc2626;
       color:white;
       padding:8px 12px;
       text-decoration:none;
       border-radius:6px;
       margin-left:5px;
       ">
       ❌ Reject
    </a>

</td>

    </tr>
    """


    # Create top match table rows
    match_rows = ""

    for match in top_matches[:5]:

        match_rows += f"""
        <tr>
            <td>{match["candidate"]}</td>
            <td>{match["job"]}</td>
            <td>{match["company"]}</td>
            <td>
                <b>{match["score"]:.1f}%</b>
            </td>
        </tr>
        """


    # ==========================================
    # DASHBOARD HTML
    # ==========================================

    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>AI Recruitment Dashboard</title>

        <style>

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                color: #222;
            }}

            .header {{
                background: #1f2937;
                color: white;
                padding: 25px 40px;
            }}

            .container {{
                padding: 35px 50px;
            }}

            .cards {{
                display: flex;
                gap: 25px;
                margin: 25px 0 40px 0;
            }}

            .card {{
                background: white;
                padding: 25px;
                border-radius: 15px;
                width: 220px;
                box-shadow: 0 4px 12px #ddd;
            }}

            .card h1 {{
                font-size: 35px;
                margin: 10px 0;
            }}

            .card p {{
                color: #666;
            }}

            .section {{
                background: white;
                padding: 25px;
                margin-bottom: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 12px #ddd;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }}

            th {{
                background: #f1f5f9;
                padding: 15px;
                text-align: left;
            }}

            td {{
                padding: 15px;
                border-bottom: 1px solid #eee;
            }}

            .score {{
                color: #16a34a;
                font-weight: bold;
            }}

            .button {{
                display: inline-block;
                padding: 12px 20px;
                margin-right: 10px;
                background: #2563eb;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            }}

            .match-button {{
                background: #16a34a;
            }}

        </style>

    </head>


    <body>

        <div class="header">

            <h1>🚀 AI Recruitment Dashboard</h1>

            <p>
                Recruiter control center
            </p>

        </div>


        <div class="container">


            <h2>📊 Platform Overview</h2>


            <div class="cards">


                <div class="card">

                    <h3>👥 Candidates</h3>

                    <h1>{candidate_count}</h1>

                    <p>
                        Registered candidates
                    </p>

                </div>


                <div class="card">

                    <h3>💼 Jobs</h3>

                    <h1>{job_count}</h1>

                    <p>
                        Available positions
                    </p>

                </div>


                <div class="card">

                    <h3>📝 Applications</h3>

                    <h1>{application_count}</h1>

                    <p>
                        Applications received
                    </p>

                </div>


            </div>


            <div class="section">

                <h2>📋 Recent Applications</h2>

                <table>

                    <tr>

                        <th>ID</th>

                        <th>Candidate</th>

                        <th>Job</th>

                        <th>Company</th>

                        <th>Status</th>

                    </tr>

                    {rows}

                </table>

            </div>


            <div class="section">

                <h2>🏆 Top Candidate Matches</h2>

                <p>
                    Candidates ranked by AI skill matching score.
                </p>

                <table>

                    <tr>

                        <th>Candidate</th>

                        <th>Job</th>

                        <th>Company</th>

                        <th>Match Score</th>

                    </tr>

                    {match_rows}

                </table>

            </div>


            <a
                class="button"
                href="/"
            >
                🏠 Home
            </a>


            <a
                class="button match-button"
                href="/match"
            >
                🎯 View All Candidate Matches
            </a>


        </div>

    </body>

    </html>
    """
@app.get("/dashboard")
def dashboard():
    return {
        "title": "Recruiter Dashboard",
        "total_candidates": 25,
        "applications": 18,
        "shortlisted": 7,
        "average_match_score": "78%"
    }
@app.get("/shortlist/{application_id}")
def shortlist_application(application_id: int):

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE applications
        SET status = 'Shortlisted'
        WHERE id = ?
        """,
        (application_id,)
    )

    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/dashboard",
        status_code=303
    )
@app.get("/reject/{application_id}")
def reject_application(application_id: int):

    connection = sqlite3.connect("recruitment.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE applications
        SET status = 'Rejected'
        WHERE id = ?
        """,
        (application_id,)
    )

    connection.commit()
    connection.close()

    return RedirectResponse(
        url="/dashboard",
        status_code=303
    )