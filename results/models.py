# Create your models here.
from django.db import models

class Student(models.Model):
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)  # e.g. "10"
    section = models.CharField(max_length=5, blank=True)
    email = models.EmailField(unique=True)
    # Simple password for demo – NOT for production
    password = models.CharField(max_length=128)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"


class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    student_class = models.CharField(max_length=20)  # class this subject belongs to

    def __str__(self):
        return f"{self.code} - {self.name}"


class Exam(models.Model):
    name = models.CharField(max_length=100)         # "Mid Term", "Final"
    term = models.CharField(max_length=50)          # "Term 1", "Term 2"
    date = models.DateField()
    student_class = models.CharField(max_length=20) # class for which this exam is held

    def __str__(self):
        return f"{self.name} ({self.term}) - Class {self.student_class}"


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="marks")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="marks")
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name="marks")
    marks_obtained = models.FloatField()
    max_marks = models.FloatField(default=100)

    class Meta:
        unique_together = ("student", "subject", "exam")

    def __str__(self):
        return f"{self.student.roll_no} - {self.subject.code} - {self.exam.name}"
