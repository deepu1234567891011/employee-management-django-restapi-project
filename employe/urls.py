from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView


# ViewSet Router
router = DefaultRouter()

router.register('departments-viewset', views.DepartmentViewSet)
router.register('employees-viewset', views.EmployeeViewSet)
router.register('attendance-viewset', views.AttendanceViewSet)
router.register('leave-requests-viewset', views.LeaveRequestViewSet)


urlpatterns = [

    # Department CRUD APIs - Function Based Views
    path('departments/', views.get_departments, name='get_departments'),
    path('departments/create/', views.create_department, name='create_department'),
    path('departments/update/<int:pk>/', views.update_department, name='update_department'),
    path('departments/delete/<int:pk>/', views.delete_department, name='delete_department'),

    # Employee CRUD APIs - Function Based Views
    path('employees/', views.get_employees, name='get_employees'),
    path('employees/create/', views.create_employees, name='create_employees'),
    path('employees/update/<int:pk>/', views.update_employees, name='update_employees'),
    path('employees/delete/<int:pk>/', views.delete_employees, name='delete_employees'),

    # Attendance CRUD APIs - Function Based Views
    path('attendance/', views.get_attendance, name='get_attendance'),
    path('attendance/create/', views.create_attendance, name='create_attendance'),
    path('attendance/update/<int:pk>/', views.update_attendance, name='update_attendance'),
    path('attendance/delete/<int:pk>/', views.delete_attendance, name='delete_attendance'),

    # Leave Request CRUD APIs - Function Based Views
    path('leaveRequest/', views.get_leave, name='get_leave'),
    path('leaveRequest/create/', views.create_leave, name='create_leave'),
    path('leaveRequest/update/<int:pk>/', views.update_leave, name='update_leave'),
    path('leaveRequest/delete/<int:pk>/', views.delete_leave, name='delete_leave'),

    # Generic Views - Department
    path('departments/generic/', views.DepartmentListcreate.as_view()),
    path('departments/generic/<int:pk>/', views.DepartmentDetails.as_view()),

    # Generic Views - Employee
    path('employees/generic/', views.EmployeeListcreate.as_view()),
    path('employees/generic/<int:pk>/', views.EmployeeDetails.as_view()),

    # Generic Views - Attendance
    path('attendance/generic/', views.AttendanceListcreate.as_view()),
    path('attendance/generic/<int:pk>/', views.AttendanceDetails.as_view()),

    # ViewSets + Routers
    path('', include(router.urls)),

    #JWT token
    path('login/', TokenObtainPairView.as_view(), name='login'),

]