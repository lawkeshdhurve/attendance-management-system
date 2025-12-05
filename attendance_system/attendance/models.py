from django.db import models
from student.models import Student
from teacher.models import Teacher

class Attendance(models.Model):
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=(
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    ))

    def __str__(self):
        return f"{self.student.name} - {self.teacher.name} - {self.date} - {self.status}"
