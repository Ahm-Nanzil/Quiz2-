from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from faker import Faker
from random import choice, randint, uniform
from datetime import date, timedelta, time
from employees.models import Department, Employee, Attendance, PerformanceReview, SalaryHistory

class Command(BaseCommand):
    help = "Seed database with synthetic employee data (4-5 employees minimum)."

    def add_arguments(self, parser):
        parser.add_argument('--employees', type=int, default=5, help='Number of employees to create')

    def handle(self, *args, **options):
        fake = Faker()
        # Create superuser if not exists
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created admin user (admin/admin123)'))

        # Departments
        dept_names = [('Engineering','ENG'), ('HR','HR'), ('Sales','SAL'), ('Finance','FIN')]
        departments = []
        for name, code in dept_names:
            dept, _ = Department.objects.get_or_create(
                code=code,
                defaults=dict(name=name, location=fake.city(), head=fake.name(), budget=round(uniform(50000,200000),2))
            )
            departments.append(dept)

        # Employees + related data
        n = max(4, options['employees'])
        employees = []
        for _ in range(n):
            dept = choice(departments)
            first = fake.first_name()
            last = fake.last_name()
            email = f"{first.lower()}.{last.lower()}@example.com"
            emp = Employee.objects.create(
                first_name=first,
                last_name=last,
                email=email,
                phone=fake.phone_number(),
                department=dept,
                role=choice(['Engineer','Senior Engineer','HR Specialist','Sales Rep','Accountant']),
                gender=choice(['M','F','O']),
                join_date=fake.date_between(start_date='-3y', end_date='-30d'),
                base_salary=round(uniform(40000, 120000), 2),
                is_active=True
            )
            employees.append(emp)
            # Salary history
            for i in range(randint(1,3)):
                eff_date = fake.date_between(start_date=emp.join_date, end_date='today')
                SalaryHistory.objects.create(
                    employee=emp,
                    effective_date=eff_date,
                    base_salary=round(uniform(40000, 120000), 2),
                    bonus=round(uniform(0, 10000), 2),
                    currency='USD',
                    notes='Annual adjustment'
                )
            # Performance reviews
            for i in range(randint(2,4)):
                start = fake.date_between(start_date='-1y', end_date='-3mo')
                end = start + timedelta(days=90)
                PerformanceReview.objects.create(
                    employee=emp,
                    period_start=start,
                    period_end=end,
                    score=round(uniform(5.0, 10.0), 2),
                    rating=choice(['Excellent','Good','Average']),
                    reviewer=fake.name(),
                    comments=fake.sentence(nb_words=10)
                )
            # Attendance (last 30 days)
            for d in range(30):
                the_date = date.today() - timedelta(days=d)
                status = choice(['P','P','P','P','A','L'])  # more presents
                check_in, check_out, hours = None, None, 0
                if status == 'P':
                    check_in = time(hour=9, minute=randint(0,30))
                    check_out = time(hour=17, minute=randint(0,30))
                    hours = round(uniform(7.0, 9.0), 2)
                Attendance.objects.get_or_create(
                    employee=emp,
                    date=the_date,
                    defaults=dict(status=status, check_in=check_in, check_out=check_out, hours_worked=hours, notes='')
                )

        self.stdout.write(self.style.SUCCESS(f'Created {len(employees)} employees with related data.'))
