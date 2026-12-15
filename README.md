# Campus Events

**A University Event Management and Registration Platform**

Campus Events is a web-based platform designed to simplify how universities organize events and how students discover, register for, and participate in them.

The platform provides dedicated experiences for students, event organizers, and administrators, with a focus on reliable registration, capacity management, and an organized waiting-list system.

## Project Status

**Core implementation completed; final verification and deployment preparation are in progress.**

The application includes authentication, role-based access control, event management, student registration, waiting-list management, and automated testing.

The project has a verified GitHub Actions CI workflow with 38 passing tests.

## Key Features

- Browse, search, and filter upcoming university events.
- View event information, schedules, and venues.
- Register for events and cancel eligible registrations.
- Automatically assign waiting-list positions.
- Promote the earliest eligible waiting-list participant when a confirmed registration is cancelled.
- Create, update, and cancel events as an organizer.
- View event participants and waiting-list information.
- Manage user accounts and application roles through administrator functionality.
- Enforce server-side role-based access control.
- Protect registration capacity through database transactions and row-level locking.
- Run automated tests through GitHub Actions.

## User Roles

| Role | Main Responsibilities |
|---|---|
| **Student** | Discover events, register, cancel registrations, and track participation status. |
| **Organizer** | Create and manage own events and monitor participants. |
| **Administrator** | Manage users and assign organizer privileges. |

## Core Business Rules

The system is designed to enforce seven essential business rules:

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
| Database | PostgreSQL |
| Data Access | Django ORM |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Automated Testing | Django Test Framework |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Continuous Integration | GitHub Actions |

## Architecture

Campus Events follows a modular monolithic architecture based on Django's Model-View-Template (MVT) pattern, enhanced with a dedicated Service Layer.

The project is organized into three main Django applications:

- **Accounts:** User authentication, account management, and role-based access control.
- **Events:** Event creation, updating, cancellation, and event discovery.
- **Registrations:** Student registration, cancellation, waiting-list management, and automatic promotion.

### Architectural Layers

The application separates responsibilities across the following layers:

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

Critical registration operations use database transactions and row-level locking through `select_for_update()` to prevent concurrent requests from exceeding event capacity.

Database constraints also enforce important integrity requirements, including unique active registrations and valid event capacity.

### Architectural Principles

- Separation of concerns.
- Centralized business logic.
- Server-side authorization.
- Transactional consistency.
- Database-level integrity constraints.
- Automated testing of critical operations.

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

Open `.env` and configure the following variables:

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | A unique and secret Django key. |
| `DJANGO_DEBUG` | Set to `False` for the default configuration. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hostnames. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted origins, including URL schemes. |
| `DJANGO_SECURE_SSL_REDIRECT` | Enable HTTPS redirection after HTTPS is configured. |
| `DJANGO_SESSION_COOKIE_SECURE` | Enable secure session cookies when using HTTPS. |
| `DJANGO_CSRF_COOKIE_SECURE` | Enable secure CSRF cookies when using HTTPS. |
| `DB_NAME` | PostgreSQL database name. |
| `DB_USER` | PostgreSQL database username. |
| `DB_PASSWORD` | PostgreSQL database password. |
| `DB_HOST` | Use `db` when running through Docker Compose. |
| `DB_PORT` | PostgreSQL port (5432 by default). |

For local Docker development, configure the secure-cookie options according to the HTTP/HTTPS setup. Enable them when the application is served over HTTPS.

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

This stops and removes the containers while preserving the PostgreSQL database volume. Database data remains stored in Docker's persistent volume.

To remove containers without deleting database data, do not use the `-v` option.

## Demo Accounts

The following accounts are intended for demonstration and evaluation.

| Role | Username | Password |
|---|---|---|
| Student | `[Add student username]` | `[Add student password]` |
| Organizer | `[Add organizer username]` | `[Add organizer password]` |
| Administrator | `[Add admin username]` | `[Add admin password]` |

Replace these placeholders with dedicated test-account credentials before submitting the project.

Do not publish personal accounts or production credentials in this section.

## Quality Assurance

Automated testing is used to verify the correctness, reliability, and security of the application.

### Test Coverage

The test suite covers:

- All seven business rules (R1–R7).
- Authentication and authorization.
- Role-based access restrictions.
- Event ownership and management.
- Duplicate registration prevention.
- Waiting-list ordering and automatic promotion.
- Concurrent registration and capacity enforcement.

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

### Continuous Integration

GitHub Actions automatically runs the test suite on every push and pull request targeting the `main` branch.

The CI workflow performs:

1. Python environment setup.
2. Dependency installation.
3. Django system checks.
4. Automated test execution using PostgreSQL.

**Latest verified CI result:**

- Workflow: Django CI
- Tests passed: 38
- Tests failed: 0
- Result: Successful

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

Campus Events aims to deliver a reliable, maintainable, and user-friendly university event management system, while demonstrating sound software engineering principles and responsible AI-assisted development.

---

**Campus Events — Discover. Register. Participate.**