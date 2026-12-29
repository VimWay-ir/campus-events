# Campus Events — Engineering Guidelines

## 1. Project Overview

Campus Events is a university event management and registration platform.

The application supports three user roles:

- Student
- Organizer
- Administrator

Its primary objectives are to provide reliable event discovery, registration, capacity management, waiting-list functionality, and role-based administration.

All implementation decisions must comply with the university project specification and the business rules defined in this document.

## 2. Technology Stack

The project uses the following technologies:

- Python 3.11
- Django 5.2
- PostgreSQL
- Django ORM
- HTML, CSS, JavaScript
- Bootstrap 5
- Django Test Framework
- Django Axes for login rate limiting
- Docker and Docker Compose
- Git and GitHub
- GitHub Actions
- Gunicorn
- WhiteNoise
- Render for deployment

Do not introduce additional frameworks or dependencies without a clear technical justification.

Capacitor may be considered in the future for an Android application. The web application remains the primary implementation target.

## 3. Architecture

Follow a modular monolithic architecture based on Django's Model-View-Template (MVT) pattern, enhanced with a dedicated Service Layer and Selectors.

The project consists of three main Django applications:

- `accounts`: Authentication, user management, dashboards, and role-based access control.
- `events`: Event creation, management, discovery, modification, and cancellation.
- `registrations`: Student registration, cancellation, waiting-list management, and automatic promotion.

Maintain strict separation of responsibilities.

### Models Layer

Responsible for:

- Entity and relationship definitions.
- Database field definitions.
- Database-level integrity constraints.
- Unique constraints and indexes.
- Simple model-level behavior.

Models must not contain complex business workflows.

### Views Layer

Responsible for:

- Handling HTTP requests and responses.
- Calling application services and selectors.
- Applying authentication and authorization checks.
- Returning appropriate HTTP responses.

Views must not implement business rules or contain unnecessarily complex database queries.

### Forms Layer

Responsible for:

- Input validation.
- Form-level error handling.
- Normalizing and validating user-submitted data.

Forms must not execute business workflows or replace service-level validation.

### Services Layer

Business operations and business rules must be implemented in this layer.

Examples include:

- Event creation and modification.
- Event cancellation.
- Student registration.
- Registration cancellation.
- Waiting-list management.
- Automatic participant promotion.
- Capacity validation.

Services must enforce relevant business invariants regardless of which view or interface invokes them.

Critical operations must use appropriate transaction boundaries and database locking.

### Selectors Layer

Responsible for read-only data access and reusable query logic.

Examples include:

- Upcoming event listings.
- Event details.
- Confirmed participants.
- Ordered waiting lists.
- Student registration history.
- Organizer event summaries.

Selectors must not modify application state.

Use appropriate ORM optimization techniques, including `select_related`, `prefetch_related`, `annotate`, and subqueries where they improve query efficiency.

### Templates Layer

Responsible exclusively for presentation.

Templates must not contain business workflows, direct database access, or authorization decisions.

## 4. Core Domain Entities

The primary domain entities are:

- User
- Event
- Registration

### User

Each user has exactly one application role:

- STUDENT
- ORGANIZER
- ADMIN

Use the project's custom Django user model.

Django staff and superuser privileges must remain consistent with application-level role permissions.

### Event

An event supports:

- Title
- Description
- Category
- Start and end datetime
- Venue
- Capacity
- Organizer ownership
- Cancellation state

### Registration

A registration connects a student to an event.

Supported statuses:

- CONFIRMED
- WAITLISTED
- CANCELLED

Waiting-list ordering must be deterministic and preserve registration order.

Use a consistent ordering strategy, such as `created_at` followed by the registration primary key.

## 5. Mandatory Business Rules

Implement business rules in the Services Layer.

### R1 — Capacity Enforcement

Confirmed registrations must never exceed event capacity.

### R2 — Waiting List

When an event is full, new eligible registrations must be placed at the end of the waiting list.

### R3 — Automatic Promotion

When a confirmed registration is cancelled, the first eligible waiting-list participant must be promoted automatically.

### R4 — Duplicate Prevention

A student must not have more than one active registration for the same event.

A cancelled registration must not prevent a student from registering again when otherwise eligible.

### R5 — Past Event Restrictions

Registration and cancellation must be forbidden when the current time is greater than or equal to the event's start datetime.

### R6 — Capacity Reduction

An organizer must not reduce event capacity below the current confirmed participant count.

### R7 — Cancelled Events

Cancelled events must disappear from public event listings but remain available in students' registration history with an appropriate cancelled status.

Every business rule must have automated test coverage.

## 6. Database Integrity and Concurrency

Use PostgreSQL as the primary database.

All capacity-sensitive operations must be transactionally safe.

Requirements:

- Use `transaction.atomic()` for critical multi-step operations.
- Use appropriate row-level locking with `select_for_update()`.
- Lock the Event row before locking related Registration rows.
- Prevent race conditions during concurrent registration, cancellation, and participant promotion.
- Enforce data integrity through database constraints where appropriate.
- Avoid relying exclusively on frontend validation.
- Keep transaction boundaries inside the Services Layer.

SQLite must not be treated as sufficient evidence of PostgreSQL row-locking correctness.

PostgreSQL-backed tests are required to verify concurrency-sensitive functionality.

Tests must use appropriate transaction-aware testing techniques when validating row-level locking and concurrent operations.

Do not claim concurrency correctness solely because an operation uses `transaction.atomic()` or `select_for_update()`.

## 7. Authentication and Authorization

Implement and maintain:

- User registration.
- Login and logout.
- Server-side role-based access control.
- Object-level ownership checks.
- Appropriate administrator permissions.

Authorization must be enforced on the server.

Students must not access organizer-only or administrator-only operations.

Organizers must only modify or cancel events they own.

Administrators must have access to user management and role assignment.

Superuser privileges must not unintentionally bypass application-level restrictions.

Never rely on hidden buttons or frontend restrictions as the only security mechanism.

### Login Redirect Behavior

After successful authentication, users must be redirected to their role-specific dashboard.

The login flow must not allow a `next` parameter to override this application requirement.

Automated tests must verify the expected redirect behavior for Student, Organizer, and Administrator accounts.

### Login Rate Limiting

Use Django Axes to protect authentication endpoints against repeated failed login attempts.

The current configuration includes:

- Maximum failed attempts: 5.
- Lockout duration: 30 minutes.
- Lockout identification based on the combination of username and IP address.
- Resetting failed-attempt state after successful authentication.
- HTTP 429 for lockout responses.

Do not weaken these protections without a documented security justification.

## 8. Testing Requirements

Use Django's built-in Test Framework for automated tests.

The standard test command is:

```bash
python manage.py test
```

When using the project's Docker environment, run tests inside the application container:

```bash
docker exec campus_events_web python manage.py test
```

The PostgreSQL database container must be running and accessible to the application container.

Tests must cover:

- All business rules R1–R7.
- Authentication and logout.
- Role-based permissions.
- Organizer ownership restrictions.
- Duplicate registration prevention.
- Waiting-list ordering.
- Automatic participant promotion.
- Event capacity validation.
- Login rate limiting.
- Relevant query-performance behavior.
- Concurrent registration and capacity enforcement.

Use appropriate database-backed transaction tests for concurrency-sensitive functionality.

PostgreSQL must be used to verify row-locking behavior.

Every new business operation must include relevant automated tests.

Do not remove, skip, or weaken existing tests merely to make the test suite pass.

Report the exact test command, execution environment, number of tests, and result when presenting verification results.

## 9. Security Standards

- Validate all untrusted input on the server.
- Use Django's built-in security mechanisms.
- Protect against unauthorized object access.
- Never expose passwords, secret keys, or database credentials.
- Store environment-specific configuration in environment variables.
- Never commit `.env` files, production backups, or secrets.
- Use secure session and authentication practices.
- Use secure cookie settings when serving the application over HTTPS.
- Enforce HTTPS in production.
- Configure appropriate security response headers.
- Use CSRF protection for state-changing requests.
- Use login rate limiting.
- Avoid raw SQL unless there is a documented technical justification.
- Review dependencies and their security implications before introducing them.

Security settings must distinguish between development and production environments.

## 10. Code Quality Standards

- Follow PEP 8.
- Use meaningful names.
- Prefer small, focused functions.
- Avoid unnecessary duplication.
- Use type hints where they improve clarity.
- Handle expected errors explicitly.
- Keep dependencies justified and documented.
- Avoid unnecessary architectural complexity.
- Preserve existing behavior unless a change is required.
- Do not modify unrelated files without a clear reason.

## 11. Internationalization and User Interface

The application should support:

- Persian (RTL).
- English (LTR).
- User-selectable language.
- Responsive desktop and mobile web interfaces.

Keep presentation separate from business logic.

Persian and English layouts must be tested independently when implemented.

Ensure that interface changes do not break existing functionality or accessibility.

## 12. Continuous Integration

Use GitHub Actions to:

- Set up Python 3.11.
- Install project dependencies.
- Configure a PostgreSQL test database.
- Apply database migrations where required.
- Execute automated tests.
- Report failures clearly.

Tests must run on every push and pull request targeting the `main` branch.

The CI environment must use PostgreSQL for concurrency-sensitive tests.

Do not report CI verification as successful unless the corresponding workflow has actually completed successfully.

A successful CI run must be associated with its exact commit SHA. Documentation-only commits must not be described as CI-verified unless their corresponding workflow has completed successfully.

## 13. Documentation

Keep the following documentation accurate and up to date:

- `README.md`
- `AGENTS.md`
- `PROMPTS.md`
- Architecture documentation, where applicable.
- Business rules documentation.
- Testing documentation.
- Deployment documentation.

Document significant architectural decisions and explain non-obvious implementation choices.

Record important AI-assisted development prompts, implementation decisions, and verification steps in `PROMPTS.md`.

Documentation must reflect the actual implementation. Do not describe planned or unverified functionality as completed.

## 14. AI-Assisted Development Rules

AI-generated code must never be accepted without review.

Before completing a task:

1. Understand the relevant requirements.
2. Inspect the existing project structure and affected code.
3. Identify affected layers and components.
4. Implement the smallest appropriate change.
5. Review the resulting code for correctness, security, and maintainability.
6. Run relevant automated tests.
7. Review the final changes.
8. Update documentation when necessary.
9. Report changed files and actual verification results.

Never claim that a feature, deployment, or test works unless it has actually been verified.

If a requirement is ambiguous, identify the ambiguity rather than silently inventing behavior.

Do not overwrite existing user work or discard uncommitted changes without explicit approval.

## 15. Definition of Done

A task is complete only when:

- Its requirements are satisfied.
- The implementation follows the defined architecture.
- Relevant tests pass.
- Security and authorization implications are reviewed.
- Documentation is updated when necessary.
- No unrelated functionality is broken.
- Verification results are accurately reported.

**Primary engineering principle: Correctness, security, maintainability, and verifiability take priority over implementation speed.**