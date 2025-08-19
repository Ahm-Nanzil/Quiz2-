from django.db.models import Count, Avg, Q, F, DurationField, ExpressionWrapper
from django.http import HttpResponse
from django.utils import timezone
from rest_framework import viewsets, permissions, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.decorators import action, permission_classes
from django_filters.rest_framework import DjangoFilterBackend

from django.views.generic import TemplateView
from rest_framework.pagination import PageNumberPagination

from .models import Department, Employee, Attendance, PerformanceReview, SalaryHistory
from .serializers import DepartmentSerializer, EmployeeSerializer, AttendanceSerializer, PerformanceReviewSerializer, SalaryHistorySerializer

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

class DepartmentViewSet(BaseViewSet):
    queryset = Department.objects.all().order_by('name')
    serializer_class = DepartmentSerializer
    search_fields = ['name','code']
    ordering_fields = ['name','budget']
    filterset_fields = ['code','location']

class EmployeeViewSet(BaseViewSet):
    queryset = Employee.objects.select_related('department').all().order_by('id')
    serializer_class = EmployeeSerializer
    search_fields = ['first_name','last_name','email','role']
    ordering_fields = ['join_date','base_salary','last_name']
    filterset_fields = ['department','is_active','gender']

class AttendanceViewSet(BaseViewSet):
    queryset = Attendance.objects.select_related('employee').all().order_by('-date')
    serializer_class = AttendanceSerializer
    search_fields = ['employee__first_name','employee__last_name','notes']
    ordering_fields = ['date','hours_worked']
    filterset_fields = ['status','employee','date']

class PerformanceReviewViewSet(BaseViewSet):
    queryset = PerformanceReview.objects.select_related('employee').all().order_by('-period_end')
    serializer_class = PerformanceReviewSerializer
    search_fields = ['employee__first_name','employee__last_name','rating','reviewer']
    ordering_fields = ['score','period_end']
    filterset_fields = ['employee','rating']

class SalaryHistoryViewSet(BaseViewSet):
    queryset = SalaryHistory.objects.select_related('employee').all().order_by('-effective_date')
    serializer_class = SalaryHistorySerializer
    search_fields = ['employee__first_name','employee__last_name','currency']
    ordering_fields = ['effective_date','base_salary','bonus']
    filterset_fields = ['employee','currency']

class SummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'summary'

    def get(self, request):
        # Employees per department
        employees_by_dept = Department.objects.annotate(count=Count('employees')).values('name','count').order_by('name')
        # Average salary per dept
        avg_salary_by_dept = Department.objects.annotate(avg_salary=Avg('employees__base_salary')).values('name','avg_salary').order_by('name')
        # Attendance last 30 days
        from datetime import date, timedelta
        start = date.today() - timedelta(days=30)
        attendance_rates = Attendance.objects.filter(date__gte=start).values('status').annotate(count=Count('id')).order_by('status')
        # Top performers
        top_performers = PerformanceReview.objects.values('employee__first_name','employee__last_name').annotate(avg_score=Avg('score')).order_by('-avg_score')[:5]

        return Response({
            'employees_by_department': list(employees_by_dept),
            'avg_salary_by_department': list(avg_salary_by_dept),
            'attendance_last_30_days': list(attendance_rates),
            'top_performers': list(top_performers),
        })

class ExportEmployeesCSV(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        import csv
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="employees.csv"'
        writer = csv.writer(response)
        writer.writerow(['id','first_name','last_name','email','department','role','join_date','base_salary','is_active'])
        for e in Employee.objects.select_related('department').all():
            writer.writerow([e.id, e.first_name, e.last_name, e.email, e.department.name if e.department else '', e.role, e.join_date, e.base_salary, e.is_active])
        return response

class HealthCheckView(APIView):
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response({'status': 'ok'})

class DashboardView(TemplateView):
    template_name = 'dashboard.html'
