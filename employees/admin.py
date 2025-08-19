from django.contrib import admin
from .models import Department, Employee, Attendance, PerformanceReview, SalaryHistory

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name','code','location','budget')
    search_fields = ('name','code')

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','department','role','base_salary','is_active')
    list_filter = ('department','is_active')
    search_fields = ('first_name','last_name','email')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('employee','date','status','hours_worked')
    list_filter = ('status',)

@admin.register(PerformanceReview)
class PerformanceReviewAdmin(admin.ModelAdmin):
    list_display = ('employee','period_start','period_end','score','rating','reviewer')
    list_filter = ('rating',)

@admin.register(SalaryHistory)
class SalaryHistoryAdmin(admin.ModelAdmin):
    list_display = ('employee','effective_date','base_salary','bonus','currency')
