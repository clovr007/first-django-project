from rest_framework.routers import DefaultRouter
from django.urls import include, path
from Uno import views


router=DefaultRouter()

router.register(r'courses',views.CourseViewSet)
router.register(r'students',views.StudentViewSet)
router.register(r'departments',views.DepartmentViewSet)

urlpatterns = [
    path('students/',views.student_list,name='students'),
    path('courses/', views.course_list),
    path('departments/', views.department_list),
    path('students/', views.student_list),
    path('register-students/',views.student_create,name='students_create'),
    path('register/',views.register_user,name='register'),
    path ('delete-student/<int:id>/',views.delete_students),
    path("profile/,<int:id>/",views.student_profile),
    path('api/', include(router.urls)),
    #path("api/departments/",views.api_course_list),
]