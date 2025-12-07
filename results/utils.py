from .models import Mark, Student, Subject

PASS_PERCENT = 40  # tweak if you want

def calculate_total(student, exam):
    marks = Mark.objects.filter(student=student, exam=exam)
    total_obtained = sum(m.marks_obtained for m in marks)
    total_max = sum(m.max_marks for m in marks)
    return total_obtained, total_max


def calculate_percentage(student, exam):
    total_obtained, total_max = calculate_total(student, exam)
    if total_max == 0:
        return 0
    return round((total_obtained / total_max) * 100, 2)

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= PASS_PERCENT:
        return "E"
    else:
        return "F"

def is_pass(student, exam):
    percentage = calculate_percentage(student, exam)
    return percentage >= PASS_PERCENT

def get_overall_statistics(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    total_students = students.count()
    passed_students = 0
    failed_students = 0

    for student in students:
        # consider only those who have marks for this exam
        if Mark.objects.filter(student=student, exam=exam).exists():
            if is_pass(student, exam):
                passed_students += 1
            else:
                failed_students += 1

    if total_students > 0:
        pass_percentage = (passed_students / total_students) * 100
    else:
        pass_percentage = 0

    return {
        "total_students": total_students,
        "passed_students": passed_students,
        "failed_students": failed_students,
        "pass_percentage": round(pass_percentage, 2),
    }

def get_top_performers(exam, top_n=5):
    students = Student.objects.filter(student_class=exam.student_class)
    student_totals = []

    for student in students:
        if Mark.objects.filter(student=student, exam=exam).exists():
            total_obtained, total_max = calculate_total(student, exam)
            student_totals.append((student, total_obtained))

    # sort by total marks descending
    student_totals.sort(key=lambda x: x[1], reverse=True)
    return student_totals[:top_n]

def is_fail(student, exam):
    return not is_pass(student, exam)

def get_student_report(student, exam):
    marks = Mark.objects.filter(student=student, exam=exam)
    report = []
    for mark in marks:
        subject_info = {
            "subject": mark.subject.name,
            "marks_obtained": mark.marks_obtained,
            "max_marks": mark.max_marks,
        }
        report.append(subject_info)

    total_obtained, total_max = calculate_total(student, exam)
    percentage = calculate_percentage(student, exam)
    grade = calculate_grade(percentage)
    pass_status = is_pass(student, exam)

    return {
        "student": student,
        "exam": exam,
        "marks": report,
        "total_obtained": total_obtained,
        "total_max": total_max,
        "percentage": percentage,
        "grade": grade,
        "pass_status": pass_status,
    }

def get_class_report(student_class, exam):
    students = Student.objects.filter(student_class=student_class)
    return [get_student_report(student, exam) for student in students]

def get_subject_report(subject, exam):
    marks = Mark.objects.filter(subject=subject, exam=exam)
    subject_report = []
    for mark in marks:
        subject_report.append({
            "student": mark.student,
            "marks_obtained": mark.marks_obtained,
            "max_marks": mark.max_marks,
        })
    return subject_report

def get_exam_report(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    return [get_student_report(student, exam) for student in students]

def get_overall_statistics(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    total_students = students.count()
    passed_students = sum(1 for student in students if is_pass(student, exam))
    failed_students = total_students - passed_students
    pass_percentage = (passed_students / total_students * 100) if total_students > 0 else 0

    return {
        "total_students": total_students,
        "passed_students": passed_students,
        "failed_students": failed_students,
        "pass_percentage": round(pass_percentage, 2),
    }


def get_subject_toppers(subject, exam, top_n=5):
    marks = Mark.objects.filter(subject=subject, exam=exam)
    student_marks = [(mark.student, mark.marks_obtained) for mark in marks]
    student_marks.sort(key=lambda x: x[1], reverse=True)
    return student_marks[:top_n]

def get_failed_students(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    return [student for student in students if is_fail(student, exam)]

def get_passed_students(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    return [student for student in students if is_pass(student, exam)]

def get_average_marks_per_subject(exam):
    subjects = Subject.objects.filter(student_class=exam.student_class)
    average_marks = {}
    for subject in subjects:
        marks = Mark.objects.filter(subject=subject, exam=exam)
        total_obtained = sum(m.marks_obtained for m in marks)
        count = marks.count()
        average = (total_obtained / count) if count > 0 else 0
        average_marks[subject.name] = round(average, 2)
    return average_marks

def get_grade_distribution(exam):
    students = Student.objects.filter(student_class=exam.student_class)
    grade_distribution = {}
    for student in students:
        percentage = calculate_percentage(student, exam)
        grade = calculate_grade(percentage)
        grade_distribution[grade] = grade_distribution.get(grade, 0) + 1
    return grade_distribution

def get_student_ranking(student, exam):
    students = Student.objects.filter(student_class=exam.student_class)
    student_percentages = []
    for s in students:
        percentage = calculate_percentage(s, exam)
        student_percentages.append((s, percentage))
    student_percentages.sort(key=lambda x: x[1], reverse=True)
    for rank, (s, _) in enumerate(student_percentages, start=1):
        if s == student:
            return rank
    return None
