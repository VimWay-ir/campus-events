# Campus Events — Engineering Guidelines

## 1. Project Overview

Campus Events is a university event management and registration
platform. It supports three application roles:

-   Student
-   Organizer
-   Administrator

Its objectives are reliable event discovery, registration, capacity
management, waiting-list functionality, and role-based administration.

The instructor's project specification is the primary source of truth.
Implementation and documentation must not describe planned or unverified
behavior as completed.

## 2. Technology Stack

The project uses:

-   Python 3.11
-   Django 5.2
-   PostgreSQL
-   Django ORM
-   HTML, CSS, JavaScript, and Bootstrap 5
-   Django Test Framework
-   Django Axes for login rate limiting
-   Docker and Docker Compose
-   Git and GitHub
-   GitHub Actions
-   Gunicorn
-   WhiteNoise
-   Render for production hosting

Do not introduce dependencies or frameworks without a clear technical
justification. The web application remains the primary implementation
target.

## 3. Architecture

Follow a modular monolithic architecture based on Django's
Model-View-Template (MVT) pattern, extended with Service and Selector
layers.

The main Django applications are:

-   `accounts`: authentication, user management, dashboards, and
    role-based access control.
-   `events`: event creation, management, discovery, modification, and
    cancellation.
-   `registrations`: student registration, cancellation, waiting-list
    management, and automatic promotion.

### 3.1 Models

Models are responsible for:

-   Entity and relationship definitions.
-   Database field definitions.
-   Database-level integrity constraints and indexes.
-   Simple model-level behavior.

Do not place complex business workflows in models.

### 3.2 Views

Views are responsible for:

-   Handling HTTP requests and responses.
-   Calling services and selectors.
-   Applying authentication and authorization checks.
-   Returning appropriate responses.

Views must not implement business workflows or contain unnecessarily
complex data-retrieval logic.

### 3.3 Forms

Forms are responsible for:

-   Input validation and normalization.
-   Form-level error handling.
-   Validating user-submitted data.

Forms must not replace service-level business validation or execute
multi-step business workflows.

### 3.4 Services

Business operations and business rules belong in the Service Layer.

Examples include:

-   Event creation, modification, and cancellation.
-   Student registration and registration cancellation.
-   Capacity validation.
-   Waiting-list insertion and promotion.
-   Other multi-step state changes.

Services must enforce business invariants regardless of which view or
interface invokes them. Critical operations must use appropriate
transaction boundaries and database locking.

### 3.5 Selectors

Selectors are responsible for read-only data access and reusable query
logic, including:

-   Upcoming event listings and event details.
-   Confirmed participants and ordered waiting lists.
-   Student registration history and waiting-list position.
-   Organizer event summaries.

Selectors must not modify application state. Use ORM optimization
techniques such as `select_related`, `prefetch_related`, `annotate`, and
subqueries when they improve correctness or query efficiency.

Waiting-list position must use a deterministic ordering consistent with
FIFO behavior. Where timestamps are equal, use the registration primary
key as a stable tie-breaker.

### 3.6 Templates

Templates are responsible for presentation only. Do not place business
workflows, direct database access, or authorization decisions in
templates.

## 4. Core Domain Entities

The primary entities are `User`, `Event`, and `Registration`.

### User

Each account has one application role:

-   `STUDENT`
-   `ORGANIZER`
-   `ADMIN`

Use the project's custom Django user model. Django staff and superuser
flags must remain consistent with application-level authorization rules.

### Event

An event includes its title, description, category, start and end
datetimes, venue, capacity, organizer ownership, and cancellation state.

### Registration

A registration connects a student to an event. Supported statuses
include:

-   `CONFIRMED`
-   `WAITLISTED`
-   `CANCELLED`

Waiting-list ordering must be deterministic and preserve registration
order.

## 5. Mandatory Business Rules

Implement business rules in the Services Layer and provide automated
test coverage for each rule.

-   **R1 --- Capacity enforcement:** Confirmed registrations must never
    exceed event capacity.
-   **R2 --- Waiting list:** When an event is full, a new eligible
    registration is placed at the end of the waiting list.
-   **R3 --- Automatic promotion:** When a confirmed registration is
    cancelled, the first eligible waiting-list participant is promoted.
-   **R4 --- Duplicate prevention:** A student must not have more than
    one active registration for the same event. A cancelled registration
    must not prevent a later eligible registration.
-   **R5 --- Past-event restrictions:** Registration and cancellation
    are forbidden when the current time is greater than or equal to the
    event start time.
-   **R6 --- Capacity reduction:** An organizer must not reduce capacity
    below the current number of confirmed participants.
-   **R7 --- Cancelled events:** Cancelled events must disappear from
    public event listings but remain visible in students' registration
    history with an appropriate status.

The user interface should accurately communicate confirmed, waitlisted,
cancelled, and promoted registration states. A waitlisted student should
be shown their current FIFO position when available.

## 6. Database Integrity and Concurrency

Use PostgreSQL as the primary database and as the database for
concurrency-sensitive tests.

Requirements:

-   Use `transaction.atomic()` for critical multi-step operations.
-   Use appropriate row-level locking with `select_for_update()`.
-   Follow a consistent lock order; lock the Event row before related
    Registration rows where applicable.
-   Protect concurrent registration, cancellation, and promotion
    operations against capacity and ordering races.
-   Use database constraints where appropriate.
-   Do not rely solely on frontend validation.
-   Keep transaction boundaries in the Service Layer.

SQLite is not sufficient evidence of PostgreSQL row-locking correctness.
Use transaction-aware PostgreSQL tests for concurrency-sensitive
behavior.

Do not claim that every race condition is impossible merely because a
function uses `transaction.atomic()` or `select_for_update()`. State
precisely which scenarios have been tested.

## 7. Authentication and Authorization

Maintain:

-   User registration, login, and logout.
-   Server-side role-based access control.
-   Object-level ownership checks.
-   Appropriate administrator permissions.

Students must not access organizer-only or administrator-only
operations. Organizers may manage only events they own. Administrators
may manage users and assign organizer privileges.

Superuser privileges must not unintentionally bypass application-level
role restrictions. Never rely on hidden buttons or frontend restrictions
as the only security mechanism.

### 7.1 Login redirect behavior

After successful authentication, users must be redirected to their
role-specific dashboard. A `next` parameter must not override this
application requirement. Automated tests must verify the behavior for
Student, Organizer, and Administrator accounts.

### 7.2 Login rate limiting

Use Django Axes to protect authentication endpoints against repeated
failed login attempts.

The configured policy is:

-   Maximum failed attempts: 5.
-   Lockout duration: 30 minutes.
-   Lockout identification: combined username and IP address.
-   Failed-attempt state reset after successful authentication.
-   Lockout response: HTTP 429.

Do not weaken these protections without a documented security
justification. Distinguish local lockout testing from production lockout
verification; production behavior must not be described as independently
tested unless it has been safely verified.

## 8. Testing Requirements

Use Django's built-in test framework. The standard command is:

``` bash
python manage.py test
```

For the project's running Docker application container:

``` bash
docker exec campus_events_web python manage.py test
```

The PostgreSQL database must be running and accessible.

Tests must cover:

-   All business rules R1--R7.
-   Authentication and logout.
-   Role-based permissions and organizer ownership.
-   Superuser access restrictions.
-   Duplicate registration prevention.
-   Waiting-list FIFO ordering and displayed position.
-   Position updates after earlier queue entries leave the waiting list.
-   Automatic participant promotion.
-   Capacity validation and enforcement.
-   Cancelled-event registration history.
-   Login rate-limiting configuration and local behavior.
-   Relevant query-performance behavior.
-   Concurrent registration and capacity enforcement using PostgreSQL
    and appropriate transaction-aware test classes.

Every new business operation or user-visible behavior must include
relevant automated tests. Do not remove, skip, or weaken tests merely to
make the suite pass.

When reporting verification, state the exact command, environment, test
count, and observed result. Do not use historical test counts as current
results.

## 9. Security Standards

-   Validate untrusted input on the server.
-   Use Django's built-in security mechanisms.
-   Protect against unauthorized object access.
-   Never expose passwords, secret keys, database credentials, or
    production backup data.
-   Store environment-specific configuration in environment variables.
-   Never commit `.env` files, production backups, or secrets.
-   Use secure session and authentication practices.
-   Use secure cookies over HTTPS.
-   Enforce HTTPS in production.
-   Configure appropriate security response headers and HSTS.
-   Use CSRF protection for state-changing requests.
-   Use login rate limiting.
-   Avoid raw SQL unless technically justified and documented.
-   Review dependency security implications before adding packages.

Security settings must distinguish development from production.

## 10. Code Quality Standards

-   Follow PEP 8.
-   Use meaningful names.
-   Prefer small, focused functions.
-   Avoid unnecessary duplication and complexity.
-   Use type hints where they improve clarity.
-   Handle expected errors explicitly.
-   Preserve existing behavior unless a change is required.
-   Do not modify unrelated files without a clear reason.
-   Keep dependencies justified and documented.

## 11. Internationalization and User Interface

The intended interface requirements include Persian (RTL), English
(LTR), language selection, and responsive desktop and mobile layouts
where implemented.

Do not claim complete bilingual or responsive coverage unless it has
been implemented and verified across the relevant pages. Test RTL and
LTR layouts independently when they are implemented. Ensure interface
changes do not break accessibility or existing workflows.

## 12. Continuous Integration

GitHub Actions must:

-   Set up Python 3.11.
-   Install project dependencies.
-   Configure a PostgreSQL test database.
-   Run Django system checks.
-   Execute the automated test suite.

The workflow must run on pushes and pull requests targeting `main`.
PostgreSQL must be used for concurrency-sensitive tests.

A CI result is successful only when the corresponding workflow has
completed successfully. Associate every reported CI result with its
exact commit SHA. Do not infer CI success from local test success or
from a different commit's workflow.

## 13. Documentation

Keep the following documents accurate:

-   `README.md`
-   `AGENTS.md`
-   `PROMPTS.md`
-   Other project specifications and technical documents that are
    present in the repository.

Document significant architectural decisions and non-obvious
implementation choices. Record substantial AI-assisted work,
corrections, and verification in `PROMPTS.md`.

Documentation must reflect the actual implementation. Clearly
distinguish implemented, locally tested, CI-verified,
production-deployed, and not-yet-verified behavior.

## 14. AI-Assisted Development Rules

AI-generated code must be reviewed before acceptance.

For each substantial task:

1.  Understand the relevant requirements.
2.  Inspect the existing project structure and affected code.
3.  Identify affected layers and components.
4.  Implement the smallest appropriate change.
5.  Review correctness, security, and maintainability.
6.  Run relevant automated tests.
7.  Review the final diff.
8.  Update documentation when necessary.
9.  Report changed files and actual verification results.

Never claim that a feature, deployment, or test works unless it has been
verified. If a requirement is ambiguous, identify the ambiguity instead
of inventing behavior. Never overwrite user work or discard uncommitted
changes without explicit approval.

## 15. Definition of Done

A task is complete only when:

-   Its requirements are satisfied.
-   The implementation follows the documented architecture.
-   Relevant tests pass.
-   Security and authorization implications are reviewed.
-   Documentation is updated when necessary.
-   Unrelated functionality remains intact.
-   The final diff is reviewed.
-   Verification results are accurately reported.

**Primary engineering principle: Correctness, security, maintainability,
and verifiability take priority over implementation speed.**
