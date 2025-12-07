🧮 Student Result Management System with Analytics Dashboard

A full-stack Django web application that helps schools or colleges manage students, exams, and marks — and provides powerful visual analytics like pass percentage, subject-wise averages, and toppers using Chart.js.

📘 Overview

Student Result Management System (SRMS) is a web-based platform designed to simplify and automate academic result handling.

The application enables:

Admins/Teachers to manage students, subjects, and exams, and record marks.

Students to securely log in and view their personal scorecards, grades, and progress analytics.

Administrators to view insightful dashboards showing performance summaries across exams and subjects.

The system is built with Python (Django) on the backend, HTML/CSS/Bootstrap for the frontend, and Chart.js for interactive analytics visualization. It’s lightweight, secure, and database-driven (using SQLite/MySQL) — making it deployable in real educational institutions or online environments.

🏗️ Architecture Overview
├── student_result_system/
│   ├── manage.py
│   ├── db.sqlite3
│   ├── student_result/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── results/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   ├── utils.py
│   │   ├── views.py
│   │   └── templates/
│   │       └── results/
│   │           ├── base.html
│   │           ├── home.html
│   │           ├── admin_dashboard.html
│   │           ├── analytics_dashboard.html
│   │           ├── student_dashboard.html
│   │           ├── student_login.html
│   │           ├── subject_list.html
│   │           ├── exam_list.html
│   │           ├── mark_form.html
│   │           ├── subject_form.html
│   │           └── student_form.html
│   └── static/
│       ├── css/
│       └── js/

⚙️ Tech Stack
Layer	Technology	Description
Frontend	HTML5, CSS3, JavaScript, Bootstrap 5	Responsive UI for both students and admin panels
Backend	Python 3, Django Framework	Handles authentication, data processing, CRUD, and analytics
Database	SQLite (default) / MySQL (optional)	Stores all records (students, subjects, exams, marks)
Analytics	Chart.js	Interactive charts for averages, pass percentage, and toppers
Server	Django Development Server / Gunicorn (for deployment)	Runs backend application
Version Control	Git & GitHub	Project tracking and collaboration
🎯 Objectives

Provide an intuitive web interface for entering and viewing results.

Automatically calculate totals, percentages, and grades.

Generate subject-wise and exam-wise analytics for performance review.

Allow students to securely log in and view only their own results.

Empower administrators with visual dashboards and data insights.

🧩 Core Features
👨‍🏫 Admin / Teacher Panel

Student Management

Add / Edit / Delete student records.

Assign roll numbers, class, section, and email.

Subject Management

Create subjects and link them with specific classes.

Exam Management

Define exams (e.g., Midterm, Final Term) for specific classes.

Record exam date, name, and term.

Mark Entry

Enter or update marks for each student and subject.

Automatically calculates totals and grades.

Analytics Dashboard

Visual insights on:

Pass vs Fail percentage.

Average marks per subject.

Top 5 performers per exam.

API endpoints serve data in JSON for Chart.js visualizations.

Quick Dashboard Summary

Cards showing total students, subjects, exams, and marks entered.

Recent exam list with direct links to analytics.

Mini pass/fail doughnut chart of the latest exam.

🧑‍🎓 Student Portal

Secure Login

Students log in using roll number and password.

Personalized Dashboard

View marks for each subject in a selected exam.

See total marks, percentage, and grade.

Performance Insights

Simple progress visualization for self-assessment.

Pass/Fail status clearly indicated.

📊 Analytics Dashboard (for Admin)

Provides visual performance analytics across exams.

Chart	Description
Bar Chart	Subject-wise average marks per exam
Pie Chart	Pass vs Fail ratio
Topper Table	Top 5 students with total marks
Summary Cards	Overall pass percentage, total students, total passed, total failed

The analytics are fully dynamic — all data is aggregated via Django ORM queries and rendered through REST-style API endpoints (/api/subject-averages/, /api/pass-fail/, /api/toppers/).

🧮 Automatic Result Calculation

Implemented in utils.py:

Function	Purpose
calculate_total(student, exam)	Returns total marks obtained and max marks
calculate_percentage(student, exam)	Computes student’s percentage
calculate_grade(percentage)	Converts percentage to grade (A+, A, B, C, D, E, F)
is_pass(student, exam)	Boolean pass/fail evaluation
get_overall_statistics(exam)	Returns number of students, passed, failed, and pass%
get_top_performers(exam, top_n)	Returns top N students by total marks

Grades follow a flexible rule:

A+ : 90% and above
A  : 80–89%
B  : 70–79%
C  : 60–69%
D  : 50–59%
E  : 40–49%
F  : below 40% (Fail)

🧠 Database Schema
Table	Fields	Description
Student	roll_no, name, student_class, section, email, password	Stores student details
Subject	name, code, student_class	Subjects offered per class
Exam	name, term, date, student_class	Defines exams
Mark	student_id, subject_id, exam_id, marks_obtained, max_marks	Individual mark entries per exam

Relationships:

Mark links Student, Subject, and Exam using foreign keys.

Each student can have multiple marks per exam.

🧰 API Endpoints

These JSON APIs power the Chart.js analytics.

Endpoint	Method	Output
/api/subject-averages/?exam_id=<id>	GET	Returns list of subjects with average marks
/api/pass-fail/?exam_id=<id>	GET	Returns count of passed and failed students
/api/toppers/?exam_id=<id>	GET	Returns top 5 students for given exam

Example output for /api/subject-averages/?exam_id=1:

{
  "labels": ["Math", "Science", "English"],
  "values": [76.5, 68.4, 82.1]
}

🧭 UI Pages Overview
Page	Description	URL
Home Page	Landing page with overview, quick stats, and buttons for Student/Admin login	/
Admin Dashboard	Central control panel with summary cards, quick actions, and mini charts	/admin-panel/
Manage Students	CRUD for student data	/admin-panel/students/
Manage Subjects	CRUD for subjects	/admin-panel/subjects/
Manage Exams	CRUD for exams	/admin-panel/exams/
Enter Marks	Form to enter or update marks	/admin-panel/marks/add/
Analytics Dashboard	Charts and tables showing performance data	/admin-panel/analytics/
Student Login	Secure login for students	/student/login/
Student Dashboard	Personalized scorecard and result summary	/student/dashboard/
💻 Installation & Setup Guide

Follow these steps to run the project locally.

1️⃣ Clone Repository
git clone https://github.com/<your-username>/student-result-system.git
cd student-result-system

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # macOS/Linux

3️⃣ Install Dependencies
pip install django

4️⃣ Run Initial Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create Superuser
python manage.py createsuperuser


Enter your desired username, email, and password.

6️⃣ Run Server
python manage.py runserver


Open browser → http://127.0.0.1:8000/

🧑‍💻 Admin Workflow

Log in to Django Admin at /admin/.

Add Students, Subjects, and Exams.

Enter Marks for each student/subject/exam.

Go to /admin-panel/analytics/ → choose an exam → view charts and statistics.

🧑‍🎓 Student Workflow

Go to /student/login/

Log in using your roll number and password.

Choose the exam to view results.

View subject-wise marks, total, grade, and pass/fail status.

📈 Analytics Dashboard Preview (Output)
Visualization	Description
Bar Chart	Average marks by subject
Pie Chart	Pass vs Fail ratio
Table	Top 5 students with total marks and roll numbers
Cards	Total students, passed, failed, pass percentage

Example:

Average Marks Chart: shows comparative subject performance.

Pass/Fail Pie: gives quick health snapshot of exam results.

Topper Table: identifies best performers instantly.

🧩 Extended Features (Add-ons)
✅ Future Enhancements
Feature	Description
CSV Import/Export	Upload or download exam data in bulk
PDF Report Generation	Generate printable scorecards for each student
Class-wise Analytics	Aggregate analytics for each class or section
Role-based Authentication	Separate user roles: Admin, Teacher, Student
Search & Filters	Search by class, subject, or student name
Responsive Charts	Advanced analytics with time-based comparison
AI-powered Insights	Use ML models to predict performance trends
🎨 UI / UX Highlights

Clean, card-based Bootstrap 5 layout.

Dark navigation bar with quick links.

Mobile-friendly responsive design.

Subtle shadows and rounded corners for professional aesthetics.

Consistent button styles for actions (Add, Save, View).

Hero section on the homepage with gradient background.

Analytics dashboard with Chart.js for interactivity.

🔍 Code Highlights

Dynamic Query Aggregation

# Average marks per subject
data = (
    Mark.objects.filter(exam=exam)
    .values("subject__name")
    .annotate(avg_marks=Avg("marks_obtained"))
)


API Endpoint Example

def subject_averages_api(request):
    exam_id = request.GET.get("exam_id")
    exam = get_object_or_404(Exam, id=exam_id)
    data = (
        Mark.objects.filter(exam=exam)
        .values("subject__name")
        .annotate(avg_marks=Avg("marks_obtained"))
    )
    labels = [d["subject__name"] for d in data]
    values = [round(d["avg_marks"], 2) for d in data]
    return JsonResponse({"labels": labels, "values": values})


Result Calculation Example

def calculate_percentage(student, exam):
    total_obtained, total_max = calculate_total(student, exam)
    if total_max == 0:
        return 0
    return round((total_obtained / total_max) * 100, 2)

🧱 Security & Data Integrity

Basic authentication for student login.

Unique constraint ensures no duplicate mark entry:

class Meta:
    unique_together = ("student", "subject", "exam")


Separate dashboards prevent unauthorized data visibility.

Validation in forms ensures correct mark entry ranges.

🏁 Example Input / Output Summary
Sample Input (Admin adds marks)
Student	Subject	Exam	Marks	Max
R001	Math	Mid Term	86	100
R001	Science	Mid Term	78	100
R002	Math	Mid Term	62	100
Output (Student Dashboard)
Exam: Mid Term (Term 1)
--------------------------------
Subject      Marks   Max
Math         86       100
Science      78       100
--------------------------------
Total: 164 / 200
Percentage: 82.0%
Grade: A
Status: PASS

🧑‍🏫 Interview-Ready Project Summary

“I developed a full-stack Django web application for managing student academic results and analytics.
Teachers can manage exams, subjects, and marks, while students can view personalized results.
I implemented utility functions for automatic grade calculation and built an analytics dashboard that visualizes subject-wise averages, toppers, and pass/fail statistics using Chart.js.
The system uses Django ORM for relational data and is designed with Bootstrap for a clean, responsive interface.”

📸 Screenshots (Suggested)

You can add screenshots under /screenshots/ folder and link them like:

### Home Page
![Home Page](screenshots/home.png)

### Admin Dashboard
![Admin Dashboard](screenshots/admin_dashboard.png)

### Analytics Dashboard
![Analytics](screenshots/analytics.png)

### Student Result View
![Student Dashboard](screenshots/student_dashboard.png)

🧩 Credits

Framework: Django (Python)

Frontend: Bootstrap, HTML, CSS

Charts: Chart.js

Database: SQLite

Developer: Your Name

🧾 License

This project is open-source under the MIT License — free to use, modify, and distribute for educational or professional purposes.

🚀 Final Thoughts

This project demonstrates complete full-stack development capability:

Backend logic (CRUD, ORM, analytics)

Frontend (responsive design)

API integration (Chart.js)

Database management (relational schema)

Modular, maintainable Django architecture

It’s a resume-worthy, HR-impressing project that shows practical ability to build production-grade applications with real-world analytics.