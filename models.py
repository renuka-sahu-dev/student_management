from django.db import models
 


class data(models.Model):
    Uname = models.CharField(max_length=255)
    Fullname = models.CharField(max_length=255)
    Email = models.EmailField(max_length=255)
    Username = models.CharField(max_length=255)
    Password = models.CharField(max_length=225)
    Confirmpassword = models.CharField(max_length=225)
    department = models.CharField(max_length=255)
    student_class = models.CharField(max_length=50, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.Fullname


class Course(models.Model):
    course_id = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.course_name


class Attendance(models.Model):
    student = models.ForeignKey(data, on_delete=models.CASCADE)
    date = models.DateField()
    class_name = models.CharField(max_length=100)
    section = models.CharField(max_length=50)
    subject = models.CharField(max_length=100)
    status = models.CharField(max_length=10)

    def __str__(self):
        return self.student.Fullname
    
class Marks(models.Model):
    student = models.ForeignKey(data, on_delete=models.CASCADE)

    student_name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=50)

    exam_type = models.CharField(max_length=50)
    subject = models.CharField(max_length=100)

    total_marks = models.IntegerField()
    obtained_marks = models.IntegerField()

    grade = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.subject}"    