# Employee Analytics Project

**Author:** Abu Hasib Muhammad Nanzil  
**Date:** August 2025

A **functional, minimal prototype** that generates synthetic employee data, stores it in PostgreSQL (or SQLite fallback), exposes REST APIs with filtering, pagination, authentication, and rate-limiting, documents via Swagger, and provides a simple Chart.js dashboard.

---

## Quick Start (Local, SQLite)

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy example environment file
cp .env.example .env

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Seed sample employee data (5 employees)
python manage.py seed_data --employees 5

# Generate API token for admin (optional)
python manage.py drf_create_token admin

# Start the development server
python manage.py runserver
```

**Access URLs:**

* Swagger UI: [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)
* Redoc: [http://127.0.0.1:8000/redoc/](http://127.0.0.1:8000/redoc/)
* Dashboard: [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/)
* Health Check: [http://127.0.0.1:8000/health/](http://127.0.0.1:8000/health/)

---

## PostgreSQL Setup

1. Fill `.env` with your PostgreSQL credentials (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`).
2. The project will automatically use PostgreSQL if `DB_NAME` is present; otherwise, it falls back to SQLite.

---

## Docker (Optional)

```bash
docker compose up --build
# Access app at http://localhost:8000
# Seed sample data inside container:
docker compose exec web python manage.py seed_data --employees 5
```

---

## Authentication, Rate Limiting, and Pagination

* **Authentication:** Token & session-based. Add header `Authorization: Token <your_token>`.
* **Rate limits:** Anonymous users `50/min`, authenticated users `200/min`.
* **Pagination:** Supports `page` and `page_size`. Filtering, search, and ordering enabled on applicable endpoints.

---

## API Endpoints

* `GET /api/departments/`
* `GET /api/employees/`
* `GET /api/attendance/`
* `GET /api/reviews/`
* `GET /api/salaries/`
* `GET /api/summary/` — aggregated analytics
* `GET /api/employees/export/` — CSV export
* `GET /health/` — health check

All endpoints support filtering, search, and ordering where applicable.

---

## Tests

```bash
python manage.py test
```

---

## Project Notes

* Uses **5 core models:** Department, Employee, Attendance, PerformanceReview, SalaryHistory.
* Faker-based `seed_data` creates 4–5+ employees with attendance, performance ratings, and salary history.
* Swagger UI via `drf-yasg` provides interactive API documentation.
* Single-page dashboard uses Chart.js to fetch and display `/api/summary/`.
* Project structured for clarity, speed, and easy extensibility.
* Modular, clean, and maintainable code following Django best practices.

---

## Directory Structure (Summary)

```
emp_analytics_project/
│
├── emp_analytics/           # Django app
│   ├── models.py            # Database models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views
│   ├── urls.py              # App routes
│   └── ...
├── emp_analytics_project/   # Project settings
├── requirements.txt         # Dependencies
├── manage.py
├── Dockerfile               # Optional
├── docker-compose.yml       # Optional
└── README.md
```

