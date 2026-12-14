# Architecture — Campus Events

## 1. Purpose

This document defines the software architecture of Campus Events, including its architectural style, application layers, core domain entities, authorization model, data-access strategy, transaction boundaries, and implementation conventions.

The architecture is designed to ensure correctness, maintainability, security, testability, and clear separation of responsibilities.

The system will initially be implemented as a modular Django monolith. A responsive web application is the primary deliverable. Hybrid Android support is a planned extension and must not compromise the correctness or completeness of the web application.

## 2. Architectural Principles

The implementation MUST follow these principles:

1. **Separation of Concerns:** Each layer has a clearly defined responsibility.
2. **Single Responsibility:** A component should have one primary reason to change.
3. **Business Logic Isolation:** Business rules must reside in the service layer.
4. **Explicit Data Access:** Read operations should be organized through selectors; state-changing operations through services.
5. **Server-Side Authorization:** Every protected operation must be authorized on the server.
6. **Database Integrity:** Critical invariants must be enforced at both application and database levels where possible.
7. **Transactional Consistency:** Multi-step business operations must execute atomically.
8. **Concurrency Safety:** Simultaneous registrations must never cause overbooking.
9. **Testability:** Business operations must be independently testable.
10. **Traceability:** Requirements, business rules, implementation components, and tests must remain traceable.

## 3. Architectural Style

The application follows a layered architecture using Django's Model–View–Template (MVT) framework, with explicit Service and Selector layers.

The architecture can be understood as:

- Presentation Layer
- Application / Service Layer
- Data Access / Selector Layer
- Domain and Persistence Layer
- Infrastructure Layer

Django's MVT framework provides the web foundation, while the additional layers prevent business logic from becoming coupled to HTTP views or templates.

### 3.1 High-Level Architecture

    User / Browser
          |
          v
    Presentation Layer
    Views / Forms / Templates
          |
          v
    Application Layer
    Services / Use Cases
          |
          v
    Data Access Layer
    Selectors
          |
          v
    Domain & Persistence Layer
    Models / Constraints
          |
          v
    PostgreSQL Database

    Cross-cutting infrastructure:
    Authentication | Authorization | Configuration
    Logging | Testing | CI/CD | Internationalization

### 3.2 Dependency Direction

The normal application flow is from the presentation layer toward application services and data access.

- Views may call services and selectors.
- Services may use models and selectors.
- Selectors may use Django ORM and models.
- Templates receive prepared presentation data.
- Models must not depend on views, templates, or HTTP request objects.

Templates must never call services or perform database queries.

## 4. Application Layers and Responsibilities

### 4.1 Presentation Layer

**Suggested location:** `apps/*/views/`, `apps/*/forms/`, and `templates/`

Responsibilities:

- Handle HTTP requests and responses.
- Authenticate incoming requests through Django authentication.
- Validate user input through Django Forms.
- Call the appropriate service for state-changing operations.
- Call selectors for read-only data retrieval.
- Apply presentation-level formatting.
- Return HTML responses and appropriate HTTP status codes.

Restrictions:

- MUST NOT implement business rules.
- MUST NOT perform multi-step business workflows.
- MUST NOT directly manipulate registration states.
- MUST NOT implement capacity calculations for registration decisions.
- MUST NOT bypass service-layer authorization.
- MUST NOT contain direct ORM queries for application data; use selectors or services.

### 4.2 Application / Service Layer

**Suggested location:** `apps/*/services/`

This layer contains application use cases and business operations.

Responsibilities:

- Implement business rules R1–R7.
- Coordinate domain operations.
- Enforce ownership and role-related business permissions.
- Define transaction boundaries.
- Apply row-level locking where required.
- Coordinate registration, cancellation, promotion, and capacity updates.
- Raise meaningful domain or application exceptions.

Examples:

- `register_student_for_event`
- `cancel_student_registration`
- `promote_next_waitlisted_student`
- `create_event`
- `update_event`
- `cancel_event`
- `change_event_capacity`
- `grant_organizer_role`

Rules:

- State-changing operations MUST be implemented through services.
- Critical multi-step operations MUST use `transaction.atomic()`.
- Services MUST validate business preconditions.
- Services MUST NOT depend on HTTP request or template objects.
- Services MUST NOT return rendered HTML.
- A service may use selectors for read operations when appropriate.

### 4.3 Data Access / Selector Layer

**Suggested location:** `apps/*/selectors/`

Responsibilities:

- Encapsulate read-only database queries.
- Provide reusable query operations.
- Apply filtering, ordering, and related-object loading.
- Prevent query duplication across views and services.

Examples:

- `get_upcoming_events`
- `search_events`
- `get_event_details`
- `get_student_events`
- `get_organizer_events`
- `get_confirmed_participants`
- `get_ordered_waitlist`
- `get_registration_status`

Rules:

- Selectors MUST NOT modify persistent state.
- Selectors MUST NOT implement business workflows.
- Selectors MUST return predictable query results.
- Query optimization should use `select_related()` and `prefetch_related()` where appropriate.

### 4.4 Domain and Persistence Layer

**Suggested location:** `apps/*/models.py`

Core responsibilities:

- Define entities and relationships.
- Define fields and database constraints.
- Provide basic model-level behavior and representations.
- Maintain persistence-related invariants.

Models MUST NOT contain complex application workflows or coordinate multi-step registration operations.

Database constraints should be used as a final integrity safeguard, not as a replacement for service-layer validation.

### 4.5 Infrastructure Layer

**Suggested location:** `config/`, `infrastructure/`, and project-level configuration files.

Responsibilities:

- Django settings and environment configuration.
- PostgreSQL connection management.
- Authentication configuration.
- Static and media file configuration.
- Logging.
- Email integration if introduced.
- Docker and deployment configuration.
- GitHub Actions workflows.

Secrets MUST be provided through environment variables or an appropriate secret-management mechanism. They MUST NOT be committed to the repository.

## 5. Proposed Project Structure

The following is the target structure. It is a design plan, not a claim that these files have already been implemented.

    campus-events/
    |
    |-- config/
    |   |-- settings/
    |   |   |-- base.py
    |   |   |-- development.py
    |   |   |-- production.py
    |   |-- urls.py
    |   |-- asgi.py
    |   |-- wsgi.py
    |
    |-- apps/
    |   |-- accounts/
    |   |   |-- models.py
    |   |   |-- forms/
    |   |   |-- views/
    |   |   |-- services/
    |   |   |-- selectors/
    |   |   |-- tests/
    |   |
    |   |-- events/
    |   |   |-- models.py
    |   |   |-- forms/
    |   |   |-- views/
    |   |   |-- services/
    |   |   |-- selectors/
    |   |   |-- tests/
    |   |
    |   |-- registrations/
    |   |   |-- models.py
    |   |   |-- services/
    |   |   |-- selectors/
    |   |   |-- tests/
    |   |
    |   |-- core/
    |       |-- permissions.py
    |       |-- exceptions.py
    |       |-- validators.py
    |
    |-- templates/
    |   |-- base/
    |   |-- accounts/
    |   |-- events/
    |   |-- registrations/
    |   |-- dashboard/
    |
    |-- static/
    |   |-- css/
    |   |-- js/
    |   |-- images/
    |
    |-- tests/
    |   |-- integration/
    |   |-- system/
    |
    |-- scripts/
    |-- .github/
    |   |-- workflows/
    |
    |-- AGENTS.md
    |-- README.md
    |-- SRS.md
    |-- BUSINESS_RULES.md
    |-- ACCEPTANCE_CRITERIA.md
    |-- TRACEABILITY_MATRIX.md
    |-- ARCHITECTURE.md
    |-- PROMPTS.md
    |-- manage.py
    |-- pyproject.toml
    |-- Dockerfile
    |-- compose.yaml
    |-- .env.example
    |-- .gitignore

The exact module boundaries may be refined during implementation, but the architectural responsibilities MUST remain intact.

## 6. Core Domain Model

The initial domain consists of three primary entities:

- User
- Event
- Registration

### 6.1 User

The application will use a custom Django User model, configured through `AUTH_USER_MODEL` before the first database migration.

Core attributes:

- `id`
- `email`
- `username` or an explicitly selected login identifier
- `role`
- `is_active`
- `date_joined`

Application roles:

- `STUDENT`
- `ORGANIZER`
- `ADMIN`

Each user MUST have exactly one application role.

Django's `is_staff` and `is_superuser` are technical administration flags. They MUST NOT be treated as substitutes for the application's `role` field.

An application ADMIN role controls access to the application's administrative functionality. Access to Django's built-in administration site must be configured separately and securely.

### 6.2 Event

Core attributes:

- `id`
- `title`
- `description`
- `category`
- `start_datetime`
- `end_datetime`
- `venue`
- `capacity`
- `organizer`
- `status`
- `created_at`
- `updated_at`

The organizer field references the User model.

Event status:

- `ACTIVE`
- `CANCELLED`

A cancelled event is excluded from public event discovery and cannot accept new registrations.

The event record remains available for historical and administrative purposes.

### 6.3 Registration

Core attributes:

- `id`
- `student`
- `event`
- `status`
- `created_at`
- `updated_at`

Registration status:

- `CONFIRMED`
- `WAITLISTED`
- `CANCELLED`

A registration belongs to exactly one student and one event.

The database must prevent more than one active registration for the same student and event.

An active registration means a registration whose status is `CONFIRMED` or `WAITLISTED`.

A conditional unique constraint should enforce this invariant where supported by the selected database.

Historical cancelled registration records may remain in the database.

## 7. Business Rule Ownership

All business rules MUST be implemented and tested in the application/service layer.

| Rule | Primary service responsibility |
|---|---|
| R1 — Capacity | Registration service checks available capacity |
| R2 — Waiting List | Registration service assigns waitlist position |
| R3 — Automatic Promotion | Cancellation service promotes the first eligible waitlisted student |
| R4 — No Duplicates | Registration service and database constraint prevent duplicate active registrations |
| R5 — Past Events | Registration and cancellation services reject operations after event start |
| R6 — Reducing Capacity | Event service prevents capacity below confirmed count |
| R7 — Cancelled Events | Event service changes event status; selectors preserve historical visibility |

The service layer is the authoritative location for business-rule enforcement.

Database constraints provide additional protection against invalid persistent states.

## 8. Transaction and Concurrency Strategy

Registration capacity is a concurrency-sensitive resource.

Two or more students may attempt to register at nearly the same time. A simple count-then-insert operation without locking is insufficient because concurrent requests could both observe the same remaining capacity.

### 8.1 Registration Transaction

The registration operation MUST:

1. Start a database transaction.
2. Lock the relevant Event row using `select_for_update()`.
3. Re-check that the event is active and has not started.
4. Check whether the student already has an active registration.
5. Count confirmed registrations.
6. Create a `CONFIRMED` registration if capacity is available.
7. Otherwise create a `WAITLISTED` registration.
8. Commit the transaction.

The Event row is the serialization point for capacity-sensitive operations.

### 8.2 Cancellation and Promotion Transaction

When a student cancels a confirmed registration:

1. Start a database transaction.
2. Lock the Event row first.
3. Re-check that cancellation is permitted.
4. Lock and validate the student's active registration.
5. Change the registration status to `CANCELLED`.
6. If the event is active and eligible for promotion, identify the earliest waitlisted registration.
7. Lock and promote that registration to `CONFIRMED`.
8. Commit the transaction.

The waitlist must use deterministic ordering, such as `created_at` followed by primary key.

### 8.3 Capacity Update Transaction

When an organizer changes event capacity:

1. Start a transaction.
2. Lock the Event row.
3. Count confirmed registrations.
4. Reject the change if the new capacity is below that count.
5. Persist the new capacity.
6. Commit the transaction.

### 8.4 Lock Ordering

Operations that need both Event and Registration locks MUST acquire them in a consistent order:

1. Event row.
2. Registration rows.

This reduces the risk of deadlocks.

### 8.5 Database Requirement

PostgreSQL is the intended database for production and concurrency validation.

SQLite may be used for limited local experiments, but SQLite does not provide equivalent row-level locking behavior. Concurrency guarantees MUST be verified against PostgreSQL.

## 9. Event Cancellation and Registration History

Event cancellation and student registration cancellation are separate domain operations.

When an organizer cancels an event:

- The Event status changes to `CANCELLED`.
- The event is excluded from public discovery.
- New registrations are rejected.
- Existing Registration records are preserved.
- No waitlisted student is promoted.
- Students can still see the event in their personal history.
- The interface displays that the event itself has been cancelled.

The historical registration status remains distinct from the event status.

For example, a student whose registration was previously `CONFIRMED` may see:

- Registration status: Confirmed
- Event status: Cancelled

This distinction preserves historical information and avoids incorrectly treating event cancellation as an action initiated by the student.

## 10. Authorization Architecture

Authorization must be enforced on the server side.

### 10.1 Student

A Student may:

- Browse public active events.
- Search and filter events.
- View event details.
- Register for eligible events.
- Cancel their own eligible registrations.
- View their own registration history and waitlist position.

A Student MUST NOT:

- Create or modify events.
- View another student's private registration history.
- Access organizer or admin operations.

### 10.2 Organizer

An Organizer may:

- Create events.
- Update their own events.
- Cancel their own events.
- View participants of their own events.
- View confirmed participants and ordered waitlists.
- View their own event dashboard.

An Organizer MUST NOT modify or cancel events owned by another organizer.

Ownership must be checked on the server, not inferred from hidden form fields or client-side controls.

### 10.3 Admin

An Admin may:

- Access the application administration panel.
- View and manage users.
- Grant Organizer role according to authorization policy.
- Perform explicitly authorized administrative operations.

Administrative operations must be auditable where appropriate.

### 10.4 Authorization Enforcement

Use reusable permission functions, decorators, or class-based view mixins where suitable.

Services MUST independently validate critical ownership and business permissions so that a view cannot accidentally bypass them.

## 11. Internationalization and User Interface

The web application will support Persian and English.

Requirements:

- Persian interface uses right-to-left direction.
- English interface uses left-to-right direction.
- Language selection is user-controlled.
- User-facing strings should use Django's internationalization framework.
- Date, time, and number presentation should respect the active locale.
- Layouts must remain responsive on mobile and desktop browsers.
- Accessibility and semantic HTML should be considered throughout implementation.

Bootstrap 5 will be used as the initial UI framework, with custom styling for the selected visual identity.

The bilingual interface and luxury/startup visual direction are product enhancements; they must not interfere with mandatory assignment functionality.

## 12. Error Handling and Validation

Validation must occur at appropriate layers:

- Forms validate user input and presentation-level constraints.
- Services validate business preconditions and operation permissions.
- Database constraints protect persistent integrity.

Expected failures should be represented through meaningful application exceptions.

Views should translate these exceptions into appropriate user-facing messages and HTTP responses.

Sensitive implementation details, stack traces, and internal database errors must not be exposed to ordinary users.

## 13. Testing Architecture

Testing will use pytest and pytest-django.

Tests should be organized by responsibility:

- Model and constraint tests.
- Service and business-rule tests.
- Selector tests.
- View and authorization tests.
- Integration tests.
- PostgreSQL concurrency tests.

Every rule R1–R7 must have at least one automated test.

Additional required coverage includes:

- Authentication.
- Role restrictions.
- Organizer ownership.
- Duplicate registration prevention.
- Automatic waitlist promotion.
- Concurrent registration capacity safety.
- Historical visibility of cancelled events.

Concurrency tests must run against PostgreSQL in the verification environment.

## 14. Configuration and Environment Management

Configuration must be separated from source code.

The project should provide:

- `.env.example` containing variable names and safe example values.
- `.env` for local secrets, excluded from Git.
- Separate development and production settings.
- Secure production configuration.
- Database connection settings through environment variables.

Production secrets must never be committed to the repository.

## 15. Deployment Architecture

The deployment target will use:

- Django application server.
- PostgreSQL database.
- Environment-based configuration.
- Static asset collection and serving.
- HTTPS in production.
- GitHub Actions for automated verification.

Docker Compose will support reproducible local development.

The deployed application must include sample data and test accounts for Student, Organizer, and Admin roles, with credentials documented safely in the README.

## 16. Continuous Integration

GitHub Actions MUST run automated checks on every push and pull request.

The workflow should:

1. Set up the supported Python version.
2. Start a PostgreSQL service.
3. Install project dependencies.
4. Apply database migrations.
5. Run automated tests.
6. Report success or failure in GitHub Actions.

A passing CI run is required before considering an implementation change complete.

## 17. Architecture Decision Records

Significant architectural decisions should be documented with their rationale.

Initial decisions:

| ID | Decision | Rationale |
|---|---|---|
| ADR-001 | Use Django with Python 3.11 | Consistent server-side framework and maintainable implementation |
| ADR-002 | Use PostgreSQL | Transactional integrity and row-level locking |
| ADR-003 | Use a custom User model | Explicit application roles and future flexibility |
| ADR-004 | Use Service and Selector layers | Isolate business operations and read queries |
| ADR-005 | Use a modular monolith initially | Lower operational complexity and clear module boundaries |
| ADR-006 | Preserve registration history on event cancellation | Maintain accurate historical records |
| ADR-007 | Use event-row locking for capacity-sensitive operations | Serialize competing registration operations |

## 18. Definition of Architectural Completion

The architecture is considered correctly implemented only when:

- The project follows the documented layer responsibilities.
- Business rules R1–R7 are implemented in services.
- Views and templates contain no business workflows.
- Database constraints protect critical invariants.
- Role-based access control is enforced server-side.
- Organizer ownership restrictions are verified.
- Capacity-sensitive operations are transactionally safe.
- Automated tests cover the required behavior.
- PostgreSQL concurrency tests pass.
- GitHub Actions executes the test suite successfully.
- Documentation accurately reflects the implemented system.

A planned component must not be described as implemented or verified until its implementation and test evidence exist.

---

**Document status:** Architecture specification  
**Implementation status:** Not yet verified