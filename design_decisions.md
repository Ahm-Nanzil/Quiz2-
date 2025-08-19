# Design Decisions

## Why Django + DRF
- Mature ORM + migrations for quick normalized model design.
- DRF provides auth, throttling, filtering, pagination out of the box.

## Models
- **Department**: org grouping and budget context.
- **Employee**: core entity, FK to Department.
- **Attendance**: daily status with hours & check in/out.
- **PerformanceReview**: periodic scoring and reviewer comments.
- **SalaryHistory**: compensation timeline for analytics.

Each model has 7–8+ meaningful fields, normalized with FKs, and useful for analytics.

## APIs
- ViewSets + Router for CRUD + filtering/search/ordering.
- `SummaryView` returns minimal analytics payload for charts (dept sizes, avg salaries, attendance mix, top performers).

## Auth & Security
- TokenAuthentication + Session for dev UX.
- DRF throttling (anon/user) and scoped throttling for `/api/summary/`.

## Visualization
- Tiny `dashboard.html` with Chart.js. Keeps focus on API while still showing interactive charts.
- Swagger UI for discovery.

## Storage
- `.env` toggles Postgres vs SQLite. Works with Neon.tech or dockerized Postgres.

## Bonus
- Dockerfile + docker-compose.yml for quick spin-up.
- `/health/` endpoint and CSV export.
- Unit test stub and admin registration.

## Scaling Notes
- Select-related on read-heavy endpoints.
- Room to add caching on `/summary` if needed.
- Add indexes on frequent filters (e.g., `Attendance(date, employee)`).

## Time-Boxing
- Prioritized core: models -> DRF -> seed -> summary -> Swagger -> charts -> Docker.
- Left stretch: more tests, logging middleware, per-endpoint single-query optimization.
