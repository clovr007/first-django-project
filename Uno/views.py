from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student, Course, Department
from .forms import StudentForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User


# Course List
def course_list(request):
    all_courses = Course.objects.all()

    context = {
        'courses': all_courses,
        'page_title': 'Available Courses'
    }

    return render(request, 'academic/course_list.html', context)


# Department List
def department_list(request):
    all_departments = Department.objects.all()

    context = {
        'departments': all_departments,
        'page_title': 'Departments'
    }

    return render(request, 'academic/dept_list.html', context)


# Student List
def student_list(request):
    all_students = Student.objects.all()

    context = {
        'students': all_students,
        'page_title': 'Students'
    }

    return render(request, 'academic/student_list.html', context)


# Create Student (Register Student)
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():

            # get login fields safely
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '').strip()
            email = request.POST.get('email', '').strip()

            # validate login fields
            if not username or not password or not email:
                return render(request, 'academic/student_form.html', {
                    'form': form,
                    'error': 'All login fields required'
                })

            # prevent duplicate username
            if User.objects.filter(username=username).exists():
                return render(request, 'academic/student_form.html', {
                    'form': form,
                    'error': 'Username already exists'
                })

            # create user
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )

            # create student
            student = form.save(commit=False)
            student.user = user
            student.save()

            form.save_m2m()

            return redirect('course_list')

    else:
        form = StudentForm()

    return render(request, 'academic/student_form.html', {'form': form})


# Register User
def register_user(request):
    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Add this function:
def delete_students(request, id):
    # This finds the student by the ID passed in the URL
    student = get_object_or_404(Student, id=id)
    
    if request.method == 'POST':
        # If the user confirms (clicks the delete button), delete them
        student.delete()
        return redirect('student_list')
    
    # If they just visit the page, show the confirmation screen
    return render(request, 'academic/student_confirm_delete.html', {'student': student})

def student_profile(request, id):
    # Fetch the specific student using the ID from the URL
    student = get_object_or_404(Student, id=id)
    
    context = {
        'student': student,
        'page_title': f"Profile of {student.user.username if student.user else 'Student'}"
    }
    
    return render(request, 'academic/student_profile.html', context)


# JSON
from django.http import JsonResponse

def api_course_list(request):
    # 1. Get data
    courses = Course.objects.all()

    # 2. Convert Python Objects to Dictionary (Serialization)
    # We cannot send Python objects directly over the internet.
    data = {
        'count': courses.count(),
        'results': list(courses.values('name', 'code', 'credits'))
    }

    # 3. Return JSON Response (Not HTML)
    return JsonResponse(data)

from rest_framework import viewsets
from .models import Course, Student
from .serializers import CourseSerializer, DepartmentSerializer, StudentSerializer


# Course ViewSet
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


# Student ViewSet
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# Student ViewSet
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

