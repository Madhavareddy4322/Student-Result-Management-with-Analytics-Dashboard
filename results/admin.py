from django.contrib import admin
from .models import Student, Subject, Exam, Mark

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "name", "student_class", "section", "email")
    search_fields = ("roll_no", "name", "email")
    list_filter = ("student_class", "section")

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "student_class")
    search_fields = ("code", "name")
    list_filter = ("student_class",)

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("name", "term", "date", "student_class")
    list_filter = ("student_class", "term")
    search_fields = ("name", "term")

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "exam", "marks_obtained", "max_marks")
    list_filter = ("exam", "subject", "student")
    search_fields = ("student__roll_no", "student__name", "subject__code")
