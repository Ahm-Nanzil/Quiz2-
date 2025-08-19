from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, EmployeeViewSet, AttendanceViewSet, PerformanceReviewViewSet, SalaryHistoryViewSet, SummaryView, ExportEmployeesCSV

router = DefaultRouter()
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'employees', EmployeeViewSet, basename='employee')
router.register(r'attendance', AttendanceViewSet, basename='attendance')
router.register(r'reviews', PerformanceReviewViewSet, basename='review')
router.register(r'salaries', SalaryHistoryViewSet, basename='salary')

urlpatterns = [
    path('', include(router.urls)),
    path('summary/', SummaryView.as_view(), name='summary'),
    path('employees/export/', ExportEmployeesCSV.as_view(), name='export-employees'),
]
