from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator  


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    head_of_dept = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):

    SEMESTER_CHOICES = [
        (1, 'Semester 1'),
        (2, 'Semester 2'),
        (3, 'Semester 3'),
        (4, 'Semester 4'),
    ]

    # Foreign Key links Course to Department
    # If department is deleted → its courses also delete
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='courses'
    )
    

    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    semester = models.IntegerField(choices=SEMESTER_CHOICES, default=1)
    credits = models.IntegerField()

    
    syllabus = models.FileField(
        upload_to='students/syllabus/',
        validators=[FileExtensionValidator(['pdf'])],
        blank=True,
        null=True
    )
    def __str__(self):
        return f"{self.code} - {self.name}"

class Student(models.Model):
    user = models.OneToOneField( User ,on_delete=models.CASCADE, null=True, blank= True )
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    # Set once when created
    enrollment_date = models.DateField(auto_now_add=True)

    # A student can take many courses
    courses = models.ManyToManyField(Course, blank=True)

    profile_picture = models.ImageField(
        upload_to='students/profiles/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    