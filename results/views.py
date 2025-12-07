# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Avg, Count, Sum, F
from .models import Student, Subject, Exam, Mark
from .forms import (
    StudentForm, SubjectForm, ExamForm, MarkForm, StudentLoginForm
)
from .utils import (
    calculate_percentage,
    calculate_grade,
    is_pass,
    get_overall_statistics,
    get_top_performers,
)
# ---------- HOME PAGE ----------
def home(request):
    students_count = Student.objects.count()
    subjects_count = Subject.objects.count()
    exams_count = Exam.objects.count()
    marks_count = Mark.objects.count()
    latest_exam = Exam.objects.order_by("-date").first()

    context = {
        "students_count": students_count,
        "subjects_count": subjects_count,
        "exams_count": exams_count,
        "marks_count": marks_count,
        "latest_exam": latest_exam,
    }
    return render(request, "results/home.html", context)

# ---------- STUDENT AUTH & DASHBOARD ----------

def student_login(request):
    if request.method == "POST":
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            roll_no = form.cleaned_data["roll_no"]
            password = form.cleaned_data["password"]
            try:
                student = Student.objects.get(roll_no=roll_no, password=password)
                request.session["student_id"] = student.id
                return redirect("student_dashboard")
            except Student.DoesNotExist:
                messages.error(request, "Invalid credentials")
    else:
        form = StudentLoginForm()
    return render(request, "results/student_login.html", {"form": form})


def student_dashboard(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")

    student = get_object_or_404(Student, id=student_id)
    exams = Exam.objects.filter(student_class=student.student_class)
    selected_exam_id = request.GET.get("exam_id")

    selected_exam = None
    result_data = None

    if selected_exam_id:
        selected_exam = get_object_or_404(Exam, id=selected_exam_id)
        marks = Mark.objects.filter(student=student, exam=selected_exam).select_related("subject")

        percentage = calculate_percentage(student, selected_exam)
        grade = calculate_grade(percentage)

        result_data = {
            "marks": marks,
            "percentage": percentage,
            "grade": grade,
            "is_pass": is_pass(student, selected_exam),
        }

    context = {
        "student": student,
        "exams": exams,
        "selected_exam": selected_exam,
        "result_data": result_data,
    }
    return render(request, "results/student_dashboard.html", context)

# ---------- ADMIN DASHBOARD + CRUD ----------

def admin_dashboard(request):
    students_count = Student.objects.count()
    subjects_count = Subject.objects.count()
    exams_count = Exam.objects.count()
    marks_count = Mark.objects.count()

    latest_exam = Exam.objects.order_by("-date").first()
    recent_exams = Exam.objects.order_by("-date")[:5]

    context = {
        "students_count": students_count,
        "subjects_count": subjects_count,
        "exams_count": exams_count,
        "marks_count": marks_count,
        "latest_exam": latest_exam,
        "recent_exams": recent_exams,
    }
    return render(request, "results/admin_dashboard.html", context)

def student_list(request):
    students = Student.objects.all()
    return render(request, "results/student_list.html", {"students": students})


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "results/student_form.html", {"form": form})


def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, "results/subject_list.html", {"subjects": subjects})

def subject_create(request):
    if request.method == "POST":
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Subject added successfully.")
            return redirect("subject_list")
    else:
        form = SubjectForm()
    return render(request, "results/subject_form.html", {"form": form, "title": "Add Subject"})


def exam_list(request):
    exams = Exam.objects.all()
    return render(request, "results/exam_list.html", {"exams": exams})


def exam_create(request):
    if request.method == "POST":
        form = ExamForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Exam created")
            return redirect("exam_list")
    else:
        form = ExamForm()
    return render(request, "results/exam_form.html", {"form": form})


def mark_create(request):
    if request.method == "POST":
        form = MarkForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mark recorded")
            return redirect("mark_create")
    else:
        form = MarkForm()
    return render(request, "results/mark_form.html", {"form": form})

# ---------- ANALYTICS VIEW ----------

def analytics_dashboard(request):
    exams = Exam.objects.all().order_by("-date")
    selected_exam_id = request.GET.get("exam_id")

    selected_exam = None
    overall_stats = None
    top_students = None

    if exams:
        if selected_exam_id:
            selected_exam = get_object_or_404(Exam, id=selected_exam_id)
        else:
            # default to latest exam
            selected_exam = exams[0]

        overall_stats = get_overall_statistics(selected_exam)
        top_students = get_top_performers(selected_exam, top_n=5)

    context = {
        "exams": exams,
        "selected_exam": selected_exam,
        "overall_stats": overall_stats,
        "top_students": top_students,
    }
    return render(request, "results/analytics_dashboard.html", context)

# ---------- JSON APIs FOR Chart.js ----------

def subject_averages_api(request):
    exam_id = request.GET.get("exam_id")
    if not exam_id:
        return JsonResponse({"error": "exam_id is required"}, status=400)

    exam = get_object_or_404(Exam, id=exam_id)
    # avg marks per subject
    data = (
        Mark.objects.filter(exam=exam)
        .values("subject__name")
        .annotate(avg_marks=Avg("marks_obtained"))
        .order_by("subject__name")
    )
    labels = [item["subject__name"] for item in data]
    values = [round(item["avg_marks"], 2) for item in data]

    return JsonResponse({"labels": labels, "values": values})


def pass_fail_api(request):
    exam_id = request.GET.get("exam_id")
    if not exam_id:
        return JsonResponse({"error": "exam_id is required"}, status=400)

    exam = get_object_or_404(Exam, id=exam_id)
    students = Student.objects.filter(student_class=exam.student_class)

    passed = 0
    failed = 0
    for student in students:
        if Mark.objects.filter(student=student, exam=exam).exists():
            if is_pass(student, exam):
                passed += 1
            else:
                failed += 1

    return JsonResponse({"passed": passed, "failed": failed})


def toppers_api(request):
    exam_id = request.GET.get("exam_id")
    if not exam_id:
        return JsonResponse({"error": "exam_id is required"}, status=400)

    exam = get_object_or_404(Exam, id=exam_id)

    # aggregate total marks per student
    totals = (
        Mark.objects.filter(exam=exam)
        .values("student__id", "student__name", "student__roll_no")
        .annotate(total_obtained=Sum("marks_obtained"))
        .order_by("-total_obtained")[:5]
    )

    toppers = [
        {
            "name": t["student__name"],
            "roll_no": t["student__roll_no"],
            "total_obtained": t["total_obtained"],
        }
        for t in totals
    ]
    return JsonResponse({"toppers": toppers})
