# Campus Events

**A University Event Management and Registration Platform**

Campus Events is a web-based platform designed to simplify how universities organize events and how students discover, register for, and participate in them.

The platform provides dedicated experiences for students, event organizers, and administrators, with a focus on reliable registration, capacity management, security, and an organized waiting-list system.

## Project Status

**Core implementation completed; final verification and submission preparation are in progress.**

The application includes authentication, role-based access control, event management, student registration, waiting-list management, security protections, and automated testing.

The latest locally verified test suite contains **59 passing tests**.

**Production deployment:** [Campus Events](https://campus-events-352i.onrender.com)

## Key Features

- Browse, search, and filter upcoming university events.
- View event information, schedules, venues, and availability.
- Register for events and cancel eligible registrations.
- Automatically assign waiting-list positions.
- Promote the earliest eligible waiting-list participant when a confirmed registration is cancelled.
- Create, update, and cancel events as an organizer.
- View event participants and waiting-list information.
- Manage user accounts and application roles through administrator functionality.
- Enforce server-side role-based access control.
- Protect registration capacity through database transactions and row-level locking.
- Prevent duplicate active registrations.
- Apply login rate limiting using Django Axes.
- Configure secure cookies, HTTPS redirection, security headers, and HTTP Strict Transport Security (HSTS).
- Run automated tests locally and through GitHub Actions.
- Redirect users to their role-specific dashboard after successful login.

## User Roles

| Role | Main Responsibilities |
|---|---|
| **Student** | Discover events, register, cancel registrations, and track participation status. |
| **Organizer** | Create and manage own events and monitor participants. |
| **Administrator** | Manage users and assign organizer privileges. |

## Core Business Rules

The system enforces seven essential business rules:

1. **Capacity Enforcement:** Confirmed registrations must never exceed event capacity.
2. **Waiting List:** Students registering for full events are added to the end of the waiting list.
3. **Automatic Promotion:** The first eligible waiting-list participant is promoted when a confirmed registration is cancelled.
4. **Duplicate Prevention:** A student cannot register more than once for the same event while an active registration exists.
5. **Past Event Restrictions:** Registration and cancellation are forbidden after an event starts.
6. **Capacity Reduction:** Event capacity cannot be reduced below the current number of confirmed participants.
7. **Cancelled Events:** Cancelled events disappear from public listings but remain visible in students' registration history.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.11, Django 5.2 |
| Database | PostgreSQL 18 |
| Data Access | Django ORM |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Authentication | Django Authentication System |
| Login Protection | Django Axes |
| Automated Testing | Django Test Framework |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Continuous Integration | GitHub Actions |
| Production Server | Gunicorn |
| Static File Serving | WhiteNoise |
| Hosting | Render |

## Architecture

Campus Events follows a modular monolithic architecture based on Django's Model-View-Template (MVT) pattern, enhanced with dedicated Service and Selector layers.

The project is organized into three main Django applications:

- **Accounts:** User authentication, account management, and role-based access control.
- **Events:** Event creation, updating, cancellation, and event discovery.
- **Registrations:** Student registration, cancellation, waiting-list management, and automatic promotion.

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Models | Data structure, relationships, and database constraints. |
| Views | HTTP request handling, permissions, and response management. |
| Forms | Input validation and form processing. |
| Services | Business rules, transactional operations, and state changes. |
| Selectors | Reusable data retrieval and query logic. |
| Templates | User interface and presentation. |

### Data Integrity and Concurrency

PostgreSQL is used as the primary relational database.

Critical registration operations use database transactions and row-level locking through `select_for_update()` to help prevent concurrent requests from exceeding event capacity.

Database constraints also enforce important integrity requirements, including unique active registrations and valid event capacity.

Concurrency correctness must be assessed through appropriate PostgreSQL-backed transaction and concurrent-execution tests. The use of transactions and row-level locking alone does not establish that every concurrent scenario has been verified.

### Performance Optimization

The event listing functionality uses query optimization techniques, including:

- `select_related()` for related-object retrieval.
- `prefetch_related()` and `Prefetch()` for related collections.
- `annotate()` and database-level aggregation.
- Subqueries for student registration and waiting-list information.

A dedicated query-performance test measured a reduction from **53 queries to 4 queries** when retrieving a list of 10 events in the tested scenario.

### Architectural Principles

- Separation of concerns.
- Centralized business logic.
- Server-side authorization.
- Transactional consistency.
- Database-level integrity constraints.
- Efficient database access.
- Automated testing of critical operations.

## Security

The application implements multiple security protections:

- Environment-based Django secret key configuration.
- Production `DEBUG=False` configuration.
- Configurable allowed hosts and trusted CSRF origins.
- CSRF protection.
- Secure session and CSRF cookie configuration for HTTPS.
- HTTPS redirection.
- Security response headers, including `X-Content-Type-Options` and `X-Frame-Options`.
- HTTP Strict Transport Security (HSTS).
- Role-based authorization and superuser access restrictions.
- Login rate limiting through Django Axes.

### Login Rate Limiting

Django Axes is configured with the following policy:

| Setting | Configuration |
|---|---|
| Failed login limit | 5 attempts |
| Lockout duration | 30 minutes |
| Lockout parameters | Combined username and IP address |
| Reset on successful authentication | Enabled |
| Lockout HTTP status | 429 |

The lockout mechanism has been tested locally. Its migrations have also been successfully applied in the production environment.

Production administrator login was verified after deployment. Production lockout behavior has not been independently tested.

## Getting Started

### Prerequisites

Make sure the following tools are installed:

- Git
- Docker Desktop
- Docker Compose v2

### 1. Clone the Repository

```bash
git clone https://github.com/VimaCom/campus-events.git
cd campus-events
```

### 2. Configure Environment Variables

Create your local environment file from the example:

```bash
cp .env.example .env
```

Open `.env` and configure the required variables:

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | A unique and secret Django key. |
| `DJANGO_DEBUG` | Set to `False` for production. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hostnames. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins, including URL schemes. |
| `DJANGO_SECURE_SSL_REDIRECT` | Enable HTTPS redirection when HTTPS is configured. |
| `DJANGO_SESSION_COOKIE_SECURE` | Enable secure session cookies when using HTTPS. |
| `DJANGO_CSRF_COOKIE_SECURE` | Enable secure CSRF cookies when using HTTPS. |
| `DB_NAME` | PostgreSQL database name. |
| `DB_USER` | PostgreSQL database username. |
| `DB_PASSWORD` | PostgreSQL database password. |
| `DB_HOST` | Use `db` when running through Docker Compose. |
| `DB_PORT` | PostgreSQL port (5432 by default). |

For local Docker development, configure security-related environment variables according to your HTTP/HTTPS setup.

Never commit the real `.env` file or expose its secrets.

### 3. Build and Start the Application

```bash
docker compose up -d --build
```

This builds the application image and starts the Django application and PostgreSQL database.

### 4. Apply Database Migrations

```bash
docker compose exec web python manage.py migrate
```

### 5. Access the Application

Open the following address in your browser:

```text
http://localhost:8000/
```

### 6. Stop the Application

```bash
docker compose down
```

This stops and removes the containers while preserving the PostgreSQL database volume.

To remove containers without deleting database data, do not use the `-v` option.

## Quality Assurance

Automated testing is used to verify the correctness, reliability, and security of the application.

### Test Coverage

The latest verified test suite contains **59 passing tests**.

The test suite covers:

- All seven business rules (R1–R7).
- Authentication and authorization.
- Role-based access restrictions.
- Superuser access restrictions.
- Event ownership and management.
- Capacity validation and enforcement.
- Duplicate registration prevention.
- Waiting-list ordering and automatic promotion.
- Cancelled-event registration history.
- Service-layer business logic.
- Database query performance.
- Login rate-limiting configuration and behavior.

PostgreSQL is used for database-backed testing. Concurrency-sensitive behavior requires appropriate transaction-aware PostgreSQL tests and must not be inferred solely from ordinary test-suite success.

### Running Tests

The automated tests use Django's built-in test framework and PostgreSQL.

When running the application through Docker Compose, execute:

```bash
docker compose exec web python manage.py test
```

If running Django directly in a local Python environment, make sure PostgreSQL is running and the environment variables in `.env` point to the accessible database. Then execute:

```bash
python manage.py test
```

### Latest Local Test Result

**Latest verified local test suite:**

- Test framework: Django Test Framework
- Tests discovered: 59
- Tests passed: 59
- Tests failed: 0
- Environment: Docker application container with PostgreSQL
- Result: Successful

### Continuous Integration

GitHub Actions automatically runs the test suite on pushes and pull requests targeting the `main` branch.

The CI workflow performs:

1. Python environment setup.
2. Dependency installation.
3. Django system checks.
4. Automated test execution using PostgreSQL.

**Latest independently verified CI result:**

- Workflow: Django CI
- Result: Successful
- Verified code commit: `f0e6419`

The latest repository commit is `09cd7e9`, which contains the mobile screenshot and `.gitignore` updates. It does not change application code. Its corresponding CI result must be checked independently before claiming that this commit has passed CI.

## Backup and Recovery

The production PostgreSQL database has been backed up using `pg_dump` in PostgreSQL custom archive format.

The backup process was verified through:

- Successful backup creation.
- Transfer of the backup file to the local development machine.
- Archive inspection using `pg_restore --list`.
- Successful restoration into a separate test database.
- Verification of restored tables and available records.

The restoration test was performed on a separate local database without modifying the production database.

A fresh production backup was successfully created after the latest production code deployment, and its restoration was verified in a separate local test database.

Production backup files and database credentials must never be committed to the repository.

## AI-Assisted Development

AI-assisted development tools supported several stages of this project, including:

- Requirements analysis and interpretation.
- Architecture planning and design decisions.
- Implementation assistance.
- Debugging and code review.
- Test development and documentation.

AI-generated code and suggestions were reviewed and verified through engineering practices and automated tests rather than being accepted without validation.

Important development prompts, implementation decisions, corrections, and verification steps are documented chronologically in `PROMPTS.md`.

The project architecture, coding standards, business rules, database constraints, and testing requirements are documented in `AGENTS.md`.

## Development Tools

The development workflow uses:

- Git and GitHub for version control.
- Docker and Docker Compose for containerized development.
- GitHub Actions for automated continuous integration.
- Jenkins for CI/CD experimentation.
- AI-assisted coding tools for development support.

## Project Goals

Campus Events aims to deliver a reliable, maintainable, secure, and user-friendly university event management system, while demonstrating sound software engineering principles and responsible AI-assisted development.

---

**Campus Events — Discover. Register. Participate.**