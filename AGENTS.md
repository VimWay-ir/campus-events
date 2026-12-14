# AGENTS.md

# Campus Events — Engineering Guidelines

## 1. Project Overview

Campus Events is a university event management and registration platform.

The system supports three user roles:

- Student
- Organizer
- Administrator

The primary objective is to provide reliable event discovery, registration, capacity management, and waiting-list functionality.

The application must satisfy all requirements defined in the university project specification.

## 2. Technology Stack

Use the following technologies:

- Python 3.11
- Django 5.2
- PostgreSQL
- Django ORM
- HTML, CSS, JavaScript
- Bootstrap 5
- pytest and pytest-django
- Docker and Docker Compose
- Git and GitHub
- GitHub Actions

Capacitor may be used later to provide an Android application. The web application remains the primary implementation target.

## 3. Architecture

Follow an MVC-oriented architecture enhanced with a dedicated Service Layer and Selectors.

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
- Calling application services.
- Applying authentication and authorization checks.
- Returning appropriate responses.

Views must not implement business rules or contain complex database queries.

### Forms Layer

Responsible for:

- Input validation.
- Form-level error handling.
- Normalizing and validating user-submitted data.

Forms must not execute business workflows.

### Services Layer

All business operations and business rules must be implemented in this layer.

Examples include:

- Event creation and modification.
- Event cancellation.
- Student registration.
- Registration cancellation.
- Waiting-list management.
- Automatic participant promotion.
- Capacity validation.

Services must enforce authorization-sensitive business operations where appropriate.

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

### Templates Layer

Responsible exclusively for presentation.

Templates must not contain business logic, database access, or authorization decisions.

## 4. Core Domain Entities

The initial domain model consists of:

- User
- Event
- Registration

### User

Each user must have exactly one application role:

- STUDENT
- ORGANIZER
- ADMIN

Use a custom Django user model from the beginning of development.

### Event

An event must support:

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

Supported statuses must include:

- CONFIRMED
- WAITLISTED
- CANCELLED

Waiting-list ordering must be deterministic and preserve registration order.

## 5. Mandatory Business Rules

Implement all business rules in the Services Layer.

### R1 — Capacity Enforcement

Confirmed registrations must never exceed event capacity.

### R2 — Waiting List

When an event is full, new eligible registrations must be placed at the end of the waiting list.

### R3 — Automatic Promotion

When a confirmed registration is cancelled, the first eligible waiting-list participant must be promoted automatically.

### R4 — Duplicate Prevention

A student must not have more than one active registration for the same event.

### R5 — Past Event Restrictions

Registration and cancellation must be forbidden after the event starts.

### R6 — Capacity Reduction

An organizer must not reduce event capacity below the current confirmed participant count.

### R7 — Cancelled Events

Cancelled events must disappear from public event listings but remain available in students' registration history with an appropriate cancelled status.

Every business rule must have at least one automated test.

## 6. Database Integrity and Concurrency

Use PostgreSQL as the primary database.

All capacity-sensitive operations must be transactionally safe.

Requirements:

- Use `transaction.atomic()` for critical multi-step operations.
- Use appropriate row-level locking with `select_for_update()`.
- Prevent race conditions during concurrent registration and cancellation.
- Enforce data integrity through database constraints where appropriate.
- Avoid relying exclusively on frontend validation.
- Keep transaction boundaries inside the Services Layer.

SQLite must not be treated as sufficient evidence of PostgreSQL row-locking correctness.

## 7. Authentication and Authorization

Implement:

- User registration.
- Login.
- Logout.
- Server-side role-based access control.
- Object-level ownership checks.

Authorization must be enforced on the server.

Students must not access organizer-only or administrator-only operations.

Organizers must only modify or cancel events they own.

Administrators must have access to user management and role assignment.

Never rely on hidden buttons or frontend restrictions as the only security mechanism.

## 8. Testing Requirements

Use pytest and pytest-django.

Tests must cover:

- All business rules R1–R7.
- Authentication and logout.
- Role-based permissions.
- Organizer ownership restrictions.
- Duplicate registration prevention.
- Waiting-list ordering.
- Automatic promotion.
- Concurrent registration and capacity enforcement.

Use appropriate database-backed transaction tests for concurrency-sensitive functionality.

Every new business operation must include relevant automated tests.

Do not remove or weaken existing tests merely to make the test suite pass.

## 9. Security Standards

- Validate all untrusted input on the server.
- Use Django's built-in security mechanisms.
- Protect against unauthorized object access.
- Never expose passwords, secret keys, or database credentials.
- Store environment-specific configuration in environment variables.
- Never commit `.env` files or secrets.
- Follow secure authentication and session practices.
- Avoid raw SQL unless there is a documented technical justification.

## 10. Code Quality Standards

- Follow PEP 8.
- Use meaningful names.
- Prefer small, focused functions.
- Avoid unnecessary duplication.
- Use type hints where they improve clarity.
- Handle expected errors explicitly.
- Keep dependencies justified and documented.
- Do not introduce unnecessary architectural complexity.

Do not modify unrelated files without a clear reason.

## 11. Internationalization and User Interface

The application must support:

- Persian (RTL).
- English (LTR).
- User-selectable language.
- Responsive desktop and mobile web interfaces.

Keep presentation separate from business logic.

Persian and English layouts must be tested independently.

## 12. Continuous Integration

Use GitHub Actions to:

- Install project dependencies.
- Configure a PostgreSQL test database.
- Apply database migrations.
- Execute automated tests.
- Report failures clearly.

Tests must run on every push and pull request.

## 13. Documentation

Keep the following documentation up to date:

- README.md
- AGENTS.md
- PROMPTS.md
- Architecture documentation
- Business rules documentation
- Testing documentation
- Deployment documentation

Document significant architectural decisions and explain non-obvious implementation choices.

Record important AI-assisted development prompts and verification steps in PROMPTS.md.

## 14. AI-Assisted Development Rules

AI-generated code must never be accepted without review.

Before completing a task:

1. Understand the relevant requirements.
2. Inspect the existing project structure.
3. Identify affected layers and components.
4. Implement the smallest appropriate change.
5. Review the resulting code.
6. Run relevant automated tests.
7. Report changed files and verification results.

Never claim that a feature or test works unless it has actually been verified.

If a requirement is ambiguous, identify the ambiguity rather than silently inventing behavior.

## 15. Definition of Done

A task is complete only when:

- Its requirements are satisfied.
- The implementation follows the defined architecture.
- Relevant tests pass.
- Security and authorization implications are reviewed.
- Documentation is updated when necessary.
- No unrelated functionality is broken.

**Primary engineering principle: Correctness, security, maintainability, and verifiability take priority over implementation speed.**