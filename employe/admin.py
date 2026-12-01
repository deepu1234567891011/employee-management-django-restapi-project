from django.contrib import admin
from .models import Department, Employee, Attendance, LeaveRequest
# Register your models here.
@admin.register(Department)
class departmentadmin(admin.ModelAdmin):
        list_display = ('dept_id', 'dept_name', 'description', 'created_at', 'updated_at')
@admin.register(Employee)
class employeeadmin(admin.ModelAdmin):
      list_display = (
    'emp_id',
    'emp_name',
    'email',
    'phone',
    'gender',
    'salary',
    'designation',
    'joining_date',
    'department',
    'created_at',
    'updated_at'
)
@admin.register(Attendance)
class attendanceadmin(admin.ModelAdmin):
      list_display = (
    'attendance_id',
    'employee',
    'date',
    'check_in',
    'check_out',
    'status',
    'remarks',
    'created_at',
    'updated_at'
)
@admin.register(LeaveRequest)
class leaveRequestadmin(admin.ModelAdmin):
      list_display = (
    'leave_id',
    'employee',
    'leave_type',
    'start_date',
    'end_date',
    'reason',
    'status',
    'created_at',
    'updated_at'
)
