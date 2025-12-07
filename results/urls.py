from django.urls import path
from . import views

urlpatterns = [
    # Student
    path("", views.home, name="home"),
    path("student/login/", views.student_login, name="student_login"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),

    # Admin Dashboard
    path("admin-panel/", views.admin_dashboard, name="admin_dashboard"),

    # Admin CRUD
    path("admin-panel/students/", views.student_list, name="student_list"),
    path("admin-panel/students/add/", views.student_create, name="student_create"),

    path("admin-panel/subjects/", views.subject_list, name="subject_list"),
    path("admin-panel/subjects/add/", views.subject_create, name="subject_create"),

    path("admin-panel/exams/", views.exam_list, name="exam_list"),
    path("admin-panel/exams/add/", views.exam_create, name="exam_create"),

    path("admin-panel/marks/add/", views.mark_create, name="mark_create"),

    # Analytics Dashboard
    path("admin-panel/analytics/", views.analytics_dashboard, name="analytics_dashboard"),

    # APIs for charts
    path("api/subject-averages/", views.subject_averages_api, name="subject_averages_api"),
    path("api/pass-fail/", views.pass_fail_api, name="pass_fail_api"),
    path("api/toppers/", views.toppers_api, name="toppers_api"),
]
