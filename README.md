# Campus Events

**A University Event Management and Registration Platform**

Campus Events is a web-based university event management and
registration platform. It helps students discover events, register,
cancel eligible registrations, and track confirmed or waitlisted
participation. Organizers can manage their own events and monitor
participants, while administrators manage users and application roles.

## Project Status

**Core implementation completed; final submission preparation is in
progress.**

The application includes authentication, role-based authorization, event
management, student registration, FIFO waiting-list management,
automatic promotion, security protections, database-backed concurrency
handling, and automated tests.

-   **Latest local full test suite:** 60 tests passed, 0 failures.
-   **Latest repository commit:** `7f86269`.
-   **GitHub Actions:** Successful for commit `7f86269` (verified by the
    project maintainer).
-   **Production application:** [Campus
    Events](https://campus-events-352i.onrender.com).

The latest local test result, CI result, and production deployment
status are separate verification facts. A successful CI run does not by
itself prove that the same commit is deployed to production.

## Key Features

-   Browse, search, and filter upcoming university events.
-   View event descriptions, schedules, venues, and availability.
-   Register for events and cancel eligible registrations.
-   Automatically place students on a waiting list when an event is
    full.
-   Display a student's current waiting-list position.
-   Recalculate waiting-list positions as earlier entries leave the
    queue.
-   Promote the earliest eligible waiting-list participant when a
    confirmed registration is cancelled.
-   Create, update, and cancel events as an organizer.
-   View confirmed participants and the ordered waiting list.
-   Manage user accounts and application roles through administrator
    functionality.
-   Enforce server-side role-based access control and organizer
    ownership.
-   Protect capacity-sensitive operations with database transactions and
    row-level locking.
-   Prevent duplicate active registrations.
-   Apply login rate limiting using Django Axes.
-   Configure secure cookies, HTTPS redirection, security headers, and
    HTTP Strict Transport Security (HSTS).
-   Run automated tests locally and through GitHub Actions.
-   Redirect users to role-specific dashboards after successful login.

## User Roles

  -----------------------------------------------------------------------
  Role                                Main responsibilities
  ----------------------------------- -----------------------------------
  **Student**                         Discover events, register, cancel
                                      eligible registrations, and track
                                      registration status and
                                      waiting-list position.

  **Organizer**                       Create and manage owned events, and
                                      monitor confirmed participants and
                                      the waiting list.

  **Administrator**                   Manage user accounts and assign
                                      organizer privileges.
  -----------------------------------------------------------------------

## Core Business Rules

The application implements the following business rules:

1.  **R1 --- Capacity enforcement:** Confirmed registrations must never
    exceed event capacity.
2.  **R2 --- Waiting list:** Students registering for a full event are
    added to the end of the waiting list.
3.  **R3 --- Automatic promotion:** When a confirmed registration is
    cancelled, the first eligible waiting-list participant is promoted.
4.  **R4 --- Duplicate prevention:** A student cannot have more than one
    active registration for the same event.
5.  **R5 --- Past-event restrictions:** Registration and cancellation
    are forbidden once an event has started.
6.  **R6 --- Capacity reduction:** Event capacity cannot be reduced
    below the current number of confirmed participants.
7.  **R7 --- Cancelled-event history:** Cancelled events disappear from
    public event listings but remain visible in students' registration
    history with an appropriate status.

## Technology Stack

  Component                Technology
  ------------------------ ------------------------------------
  Backend                  Python 3.11, Django 5.2
  Database                 PostgreSQL 18
  Data access              Django ORM
  Frontend                 HTML, CSS, JavaScript, Bootstrap 5
  Authentication           Django Authentication System
  Login protection         Django Axes
  Automated testing        Django Test Framework
  Containerization         Docker, Docker Compose
  Version control          Git, GitHub
  Continuous integration   GitHub Actions
  Application server       Gunicorn
  Static-file serving      WhiteNoise
  Hosting                  Render

## Architecture

Campus Events follows a modular monolithic architecture based on
Django's Model-View-Template (MVT) pattern, extended with Service and
Selector layers.

The project is organized into three Django applications:

-   **Accounts:** Authentication, account management, dashboards, and
    role-based access control.
-   **Events:** Event creation, modification, cancellation, and
    discovery.
-   **Registrations:** Student registration, cancellation, waiting-list
    management, and automatic promotion.

### Architectural layers

  -----------------------------------------------------------------------
  Layer                               Responsibility
  ----------------------------------- -----------------------------------
  Models                              Data structures, relationships, and
                                      database constraints.

  Views                               HTTP request handling,
                                      authorization checks, and response
                                      management.

  Forms                               Input validation and normalization.

  Services                            Business rules, transactional
                                      operations, and state changes.

  Selectors                           Read-only data retrieval and
                                      reusable query logic.

  Templates                           User-interface presentation.
  -----------------------------------------------------------------------

Business workflows are centralized in the Service Layer. Selectors are
used for reusable read-only queries; templates are responsible for
presentation rather than business decisions.

### Data integrity and concurrency

PostgreSQL is the primary relational database. Critical registration
operations use transaction boundaries and row-level locking through
Django ORM facilities such as `select_for_update()`.

The application also uses database constraints where appropriate to
protect data integrity, including protection against duplicate active
registrations.

Concurrency claims are supported by PostgreSQL-backed transaction-aware
tests, including a concurrent registration test. These tests provide
evidence for the tested scenarios; they should not be interpreted as a
proof against every possible concurrency failure.

### Performance optimization

The application uses ORM optimization techniques including:

-   `select_related()` for related-object retrieval.
-   `prefetch_related()` and `Prefetch()` for related collections.
-   `annotate()` and database-level aggregation.
-   Subqueries for registration and waiting-list information.

A dedicated query-performance test measured a reduction from **53
queries to 4 queries** when retrieving a list of 10 events in the tested
scenario. This is a measurement for that specific test setup, not a
universal query-count guarantee.

## Security

Implemented security controls include:

-   Environment-based Django secret-key configuration.
-   `DEBUG=False` in production.
-   Configurable allowed hosts and trusted CSRF origins.
-   Django CSRF protection.
-   Secure session and CSRF cookies for HTTPS.
-   HTTPS redirection.
-   Security response headers, including `X-Content-Type-Options` and
    `X-Frame-Options`.
-   HTTP Strict Transport Security (HSTS).
-   Server-side role-based authorization and organizer ownership checks.
-   Restrictions preventing unintended superuser bypass of
    application-level role permissions.
-   Login rate limiting through Django Axes.

### Login rate limiting

The configured Django Axes policy is:

  Setting                                 Configuration
  --------------------------------------- ----------------------------------
  Failed-login limit                      5 attempts
  Lockout duration                        30 minutes
  Lockout identification                  Combined username and IP address
  Reset after successful authentication   Enabled
  Lockout response                        HTTP 429

The lockout behavior was tested locally. Axes migrations were also
applied in production, and successful production administrator login was
verified after deployment. Production lockout behavior has **not** been
independently tested.

## Getting Started

### Prerequisites

Install:

-   Git
-   Docker Desktop
-   Docker Compose v2

### 1. Clone the repository

``` bash
git clone https://github.com/VimWay-ir/campus-events.git
cd campus-events
```

### 2. Configure environment variables

Create a local environment file from the example:

``` bash
cp .env.example .env
```

On Windows PowerShell, use:

``` powershell
Copy-Item .env.example .env
```

Edit `.env` and configure the variables required by the project:

  -----------------------------------------------------------------------
  Variable                            Description
  ----------------------------------- -----------------------------------
  `DJANGO_SECRET_KEY`                 A unique, private Django secret
                                      key.

  `DJANGO_DEBUG`                      Set to `False` for production.

  `DJANGO_ALLOWED_HOSTS`              Comma-separated allowed hostnames.

  `DJANGO_CSRF_TRUSTED_ORIGINS`       Comma-separated trusted origins,
                                      including URL schemes.

  `DJANGO_SECURE_SSL_REDIRECT`        Controls HTTPS redirection.

  `DJANGO_SESSION_COOKIE_SECURE`      Enables secure session cookies when
                                      using HTTPS.

  `DJANGO_CSRF_COOKIE_SECURE`         Enables secure CSRF cookies when
                                      using HTTPS.

  `DB_NAME`                           PostgreSQL database name.

  `DB_USER`                           PostgreSQL database username.

  `DB_PASSWORD`                       PostgreSQL database password.

  `DB_HOST`                           Use `db` when running through the
                                      supplied Docker Compose
                                      configuration.

  `DB_PORT`                           PostgreSQL port, normally `5432`.
  -----------------------------------------------------------------------

Use values appropriate to the local HTTP/HTTPS setup. Never commit the
real `.env` file or expose credentials and secret keys.

### 3. Build and start the application

``` bash
docker compose up -d --build
```

### 4. Apply database migrations

``` bash
docker compose exec web python manage.py migrate
```

### 5. Open the application

``` text
http://localhost:8000/
```

### 6. Stop the application

``` bash
docker compose down
```

This stops and removes the containers while preserving the database
volume. Do not use `-v` if you intend to preserve local database data.

## Quality Assurance

The latest verified local full-suite execution reported:

  Item               Result
  ------------------ ----------------------------------------------
  Test framework     Django Test Framework
  Tests discovered   60
  Tests passed       60
  Failures           0
  Environment        Docker application container with PostgreSQL
  Result             Successful

The suite covers the R1--R7 business rules, authentication,
authorization, ownership restrictions, registration and waiting-list
behavior, cancelled-event history, query performance, and
concurrency-sensitive behavior.

Run the suite in the Docker application environment:

``` bash
docker exec campus_events_web python manage.py test
```

When using Docker Compose with the service name `web`, the equivalent
command is:

``` bash
docker compose exec web python manage.py test
```

For direct local execution, PostgreSQL must be running and the
environment variables must point to an accessible database:

``` bash
python manage.py test
```

### Continuous integration

GitHub Actions runs the Django CI workflow for pushes and pull requests
targeting `main`. The workflow sets up Python, installs dependencies,
configures PostgreSQL, runs Django checks, and executes the automated
tests.

-   **Latest verified repository commit:** `7f86269`.
-   **GitHub Actions result for that commit:** Successful.

Workflow results should always be associated with the exact commit SHA
shown by GitHub Actions.

## Backup and Recovery

The production PostgreSQL database has been backed up using `pg_dump` in
custom archive format. The backup was transferred to the local
development environment, inspected with `pg_restore --list`, and
restored into a separate test database. Restored tables and selected
record counts were inspected, and the temporary restore database was
removed afterward.

The backup and restore procedure was completed without overwriting the
production database. Production backups and database credentials are
sensitive and must never be committed to the repository.

## AI-Assisted Development

AI-assisted tools supported requirements analysis, architecture
planning, implementation guidance, debugging, code review, testing
guidance, and documentation.

AI-generated code and suggestions were reviewed and verified through
engineering practices and automated tests rather than accepted without
validation. The developer remains responsible for the correctness,
security, maintainability, and final quality of the application.

-   `AGENTS.md` documents engineering guidelines, architecture, business
    rules, and testing expectations.
-   `PROMPTS.md` records significant AI-assisted development activities,
    decisions, corrections, and verification history.

## Development Tools

The development workflow uses:

-   Git and GitHub for version control.
-   Docker and Docker Compose for local containerized development.
-   GitHub Actions for continuous integration.
-   AI-assisted coding tools for development support.

## Project Goals

Campus Events demonstrates a maintainable and secure university event
management platform while applying software engineering practices such
as separation of concerns, service-layer business logic, database
integrity, automated testing, and responsible AI-assisted development.

------------------------------------------------------------------------

**Campus Events --- Discover. Register. Participate.**

