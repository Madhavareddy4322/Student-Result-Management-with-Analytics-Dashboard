from django import forms
from .models import Student, Subject, Exam, Mark

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["roll_no", "name", "student_class", "section", "email", "password"]


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["name", "code", "student_class"]


class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = ["name", "term", "date", "student_class"]


class MarkForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ["student", "subject", "exam", "marks_obtained", "max_marks"]


class StudentLoginForm(forms.Form):
    roll_no = forms.CharField(max_length=20)
    password = forms.CharField(widget=forms.PasswordInput)
