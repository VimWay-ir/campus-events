# AI-Assisted Development Log — Campus Events

## 1. Purpose

This document records the use of AI-assisted development tools throughout the Campus Events project.

It provides transparency about:

- The objectives of AI-assisted tasks.
- The prompts and instructions used.
- The generated or modified artifacts.
- Human review and engineering decisions.
- Corrections made during development.
- Verification methods and observed results.

AI tools are used as development assistants. They do not replace engineering judgment, requirements analysis, testing, security review, or responsibility for the final software.

The prompt descriptions in this document are faithful summaries of the work performed. They are not necessarily verbatim copies of every original conversation.

## 2. AI-Assisted Development Principles

The following principles govern AI usage in this project:

1. Requirements and instructor instructions are the primary source of truth.
2. AI-generated content must be reviewed before acceptance.
3. Architectural decisions must have a technical rationale.
4. Generated code must be tested before integration.
5. Security-sensitive code requires additional review.
6. AI must not invent implementation or testing results.
7. Failed or incorrect suggestions must be corrected and documented.
8. Final responsibility for the software remains with the development team.

## 3. AI and Development Tools

| Tool | Purpose |
|---|---|
| ChatGPT | Requirements analysis, architecture design, documentation, code assistance, debugging, and review |
| Windsurf | AI-assisted development within the local code editor, if used for the recorded implementation tasks |
| Git | Version control and change history |
| GitHub | Source control hosting and collaboration |
| GitHub Actions | Automated repository verification |

Only tools actually used during the project should be represented as used tools. Tools merely considered or planned must not be presented as completed project contributions.

## 4. Prompt and Decision Log

The following entries summarize key AI-assisted activities. They describe the work performed and its verification history, rather than claiming that every generated suggestion was accepted unchanged.

### P-001 — Assignment Analysis

**Objective:** Understand the instructor's project specification and identify mandatory deliverables.

**Prompt summary:**

Analyze the supplied Campus Events assignment document. Extract all functional requirements, user roles, business rules, architectural requirements, testing obligations, deployment requirements, documentation requirements, and grading criteria. Distinguish mandatory requirements from optional enhancements.

**AI-assisted output:**

- Assignment requirements analysis.
- Functional and non-functional requirement identification.
- Role and permission breakdown.
- Identification of business rules R1–R7.
- Implementation and submission checklist.

**Human review:**

The requirements were used as the baseline for subsequent project documentation. The assignment document remains authoritative where a conflict occurs.

**Verification:** Requirements must be checked against the original assignment before final submission.

### P-002 — README Design

**Objective:** Create a professional GitHub project overview.

**Prompt summary:**

Design a README for Campus Events using professional open-source project documentation practices. Include project purpose, core features, technology stack, architecture overview, setup guidance, and project status.

**AI-assisted output:**

- `README.md`

**Human review:**

The README structure and content were refined to balance completeness and readability. Implementation status, technology descriptions, test results, and deployment claims must match the actual project state.

**Verification:** Repository presence, rendered Markdown, and setup instructions must be checked against the final implementation.

### P-003 — AI Coding Instructions

**Objective:** Define engineering rules for AI coding agents.

**Prompt summary:**

Create root-level AI development instructions defining the project architecture, layer responsibilities, business-rule ownership, database-access restrictions, testing expectations, security requirements, and coding standards.

**AI-assisted output:**

- `AGENTS.md`

**Human review:**

The instructions establish service-layer ownership of R1–R7 and prohibit business workflows in views and templates. They were subsequently updated to reflect the project's actual technology stack, testing environment, and security controls.

**Verification:** The instructions must remain consistent with the actual source code.

### P-004 — Software Requirements Specification

**Objective:** Transform assignment requirements into a structured software specification.

**Prompt summary:**

Produce a Software Requirements Specification for Campus Events, including actors, functional requirements, non-functional requirements, business rules, acceptance expectations, and scope boundaries.

**AI-assisted output:**

- `SRS.md`

**Human review:**

The specification covers the required roles, authentication, event management, registration, waiting list, participant lists, and interface requirements.

**Verification:** The specification must be reconciled with the instructor's requirements and implemented functionality.

### P-005 — Business Rules Formalization

**Objective:** Define the seven mandatory business rules precisely.

**Prompt summary:**

Formalize R1–R7 with preconditions, expected behavior, invariants, edge cases, transaction requirements, and test scenarios. Identify concurrency risks in registration and cancellation operations.

**AI-assisted output:**

- `BUSINESS_RULES.md`

**Human review:**

The rules were separated into explicit behaviors to support implementation and automated verification.

**Verification:** Business-rule correctness must be demonstrated through service implementation and automated tests.

### P-006 — Acceptance Criteria

**Objective:** Define measurable conditions for feature acceptance.

**Prompt summary:**

Convert the project requirements and business rules into uniquely identified acceptance criteria. Include normal cases, invalid cases, authorization failures, concurrency conditions, and deployment expectations.

**AI-assisted output:**

- `ACCEPTANCE_CRITERIA.md`

**Human review:**

Acceptance criteria were organized to support implementation review and testing.

**Verification:** Each criterion must be linked to implementation and actual test evidence.

### P-007 — Requirements Traceability

**Objective:** Establish traceability from assignment requirements to implementation and tests.

**Prompt summary:**

Create a requirements traceability matrix connecting instructor requirements, SRS identifiers, business rules, architectural components, acceptance criteria, and planned automated tests. Do not mark unimplemented items as verified.

**AI-assisted output:**

- `TRACEABILITY_MATRIX.md`

**Human review:**

Implementation and verification status were explicitly distinguished.

**Verification:** The matrix must be updated as implementation and test evidence become available.

### P-008 — Architecture Design

**Objective:** Define the application architecture before implementation.

**Prompt summary:**

Design a modular Django architecture with clear separation between presentation, services, selectors, models, and infrastructure. Define domain entities, authorization boundaries, transaction handling, concurrency control, and project structure.

**AI-assisted output:**

- `ARCHITECTURE.md`

**Human review:**

The design uses a modular monolith, PostgreSQL, a custom Django User model, and event-level locking for capacity-sensitive operations.

A key domain distinction was established: event cancellation is separate from student registration cancellation. Historical registration records must remain available.

**Verification:** Architecture decisions were compared with the implemented application structure.

### P-009 — Testing Strategy

**Objective:** Plan comprehensive automated testing.

**Prompt summary:**

Develop a testing strategy covering R1–R7, authentication, role-based authorization, organizer ownership, selectors, integration workflows, PostgreSQL concurrency, and GitHub Actions.

**AI-assisted output:**

- `TESTING_STRATEGY.md`

**Human review:**

PostgreSQL was selected for concurrency verification because the application uses database row-level locking.

**Verification:** The implemented test suite was executed against PostgreSQL. Test results are recorded separately from planned test coverage.

### P-010 — Security Specification

**Objective:** Define security controls and security test scenarios.

**Prompt summary:**

Prepare a security specification covering authentication, authorization, role escalation, object-level access, input validation, SQL injection, XSS, CSRF, secrets, secure deployment, logging, and security testing.

**AI-assisted output:**

- `SECURITY.md`

**Human review:**

The specification emphasizes server-side authorization, organizer ownership validation, and separation of application roles from Django administrative flags.

**Verification:** Security controls require implementation review and automated verification. The existence of this document alone does not establish a complete security audit.

### P-011 — Deployment Strategy

**Objective:** Define reproducible local and production deployment procedures.

**Prompt summary:**

Design a deployment strategy for a Django and PostgreSQL application using Docker Compose locally and a suitable hosting provider in production. Include environment variables, migrations, static files, sample accounts, CI, smoke tests, and deployment security.

**AI-assisted output:**

- `DEPLOYMENT.md`

**Human review:**

The deployment strategy was refined around Docker Compose for local development and Render for public production hosting.

**Verification:** Local containerized execution and a public Render deployment were subsequently verified. Final production smoke tests remain part of the submission checklist.

### P-012 — Django Application Implementation

**Objective:** Implement the core Campus Events application using the documented architecture.

**Prompt summary:**

Implement the Django application with separate accounts, events, and registrations modules. Follow the modular architecture and keep models, views, forms, services, and selectors responsible for distinct concerns.

**AI-assisted output:**

- Custom user and role model.
- Event and registration models.
- Application forms, views, URLs, and selectors.
- Role-specific application workflows.
- Service-layer business operations.

**Human review:**

The implementation was developed and reviewed against the documented requirements. Architectural responsibilities were kept separate, with business operations handled by service functions.

**Verification:** Application checks and automated tests were executed during development.

### P-013 — Registration Services and Business Rules

**Objective:** Implement registration, cancellation, capacity management, and waitlist behavior.

**Prompt summary:**

Implement R1–R7 in the service layer. Use database transactions and event-level row locking for capacity-sensitive operations. Preserve registration history and promote waitlisted students in deterministic FIFO order.

**AI-assisted output:**

- `registrations/services.py`
- `events/services.py`
- Related service and integration tests.

**Human review:**

The implementation uses an event-first locking order for relevant registration operations. Confirmed registrations, waitlisted registrations, and cancelled registrations are treated as distinct states.

Further service-layer work addressed capacity reduction and historical registration visibility.

**Verification:** Automated tests cover the business rules. PostgreSQL is used as the project's primary database and test environment. Actual concurrent execution behavior must be assessed separately from ordinary transaction-based tests.

### P-014 — Authentication, Authorization, and User Interface

**Objective:** Implement role-based access and the principal user workflows.

**Prompt summary:**

Review and implement authentication, role-specific dashboards, event discovery, organizer workflows, participant lists, and student registration views. Enforce permissions on the server side.

**AI-assisted output:**

- Account and dashboard workflows.
- Event listing and organizer views.
- Student registration views.
- Related templates and navigation updates.
- Role and permission tests.

**Human review:**

Role checks and ownership checks were reviewed as server-side responsibilities. Superuser behavior and role-specific dashboard routing were also reviewed.

**Verification:** Authentication and authorization tests were included in the automated suite. Dashboard navigation and access restrictions were manually checked in the browser.

### P-015 — Initial Automated Testing and Regression Verification

**Objective:** Verify application behavior through automated tests.

**Prompt summary:**

Review the test suite for business-rule coverage, authentication, role restrictions, ownership, selectors, and PostgreSQL concurrency. Execute the complete suite and investigate failures.

**AI-assisted output:**

- Application test modules.
- Business-rule and integration test cases.
- Additional regression coverage.

**Human review:**

Test failures and implementation behavior were reviewed before accepting the results.

**Historical verification result:**

An earlier recorded local full-suite execution completed successfully:

- Tests discovered: 38
- Tests passed: 38
- Failures: 0

This is a historical result, not the latest project test count.

### P-016 — Docker and Production-Style Local Execution

**Objective:** Prepare a reproducible containerized environment.

**Prompt summary:**

Configure Docker Compose for Django and PostgreSQL. Use environment-based configuration, a production-capable WSGI server, and static-file handling. Verify container health and application responses.

**AI-assisted output:**

- `Dockerfile`
- `docker-compose.yml`
- `.env.example`
- Updated `requirements.txt`
- Updated Django settings.

**Human review and corrections:**

- The application container was configured to use Gunicorn rather than Django's development server.
- WhiteNoise was configured for static-file serving.
- Static assets were collected during container startup.
- Environment variables were reviewed to avoid relying on committed secrets.
- Docker configuration and application startup behavior were checked.

**Verification result:**

- Docker image build completed.
- PostgreSQL and web containers started.
- Database migrations were checked.
- Django system checks completed without reported issues.
- Gunicorn startup was confirmed in container logs.
- The local HTTP endpoint returned an expected redirect to the event listing.

This verifies local containerized execution, not public production deployment.

### P-017 — Continuous Integration

**Objective:** Automate repository verification using GitHub Actions.

**Prompt summary:**

Create a GitHub Actions workflow that runs the Django test suite against PostgreSQL when changes are pushed to the main branch or submitted through a pull request.

**AI-assisted output:**

- `.github/workflows/django-ci.yml`

**Human review:**

The workflow was reviewed for its PostgreSQL service, Python environment, dependency installation, database configuration, and test command.

**Verification result:**

- Workflow: Django CI
- Result: Successful
- Latest verified code commit: `f0e6419`

The successful workflow is associated with commit `f0e6419`.

A later commit, `09cd7e9`, contains documentation, `.gitignore`, and mobile screenshot changes. It must not be described as CI-verified unless its corresponding workflow has independently completed successfully.

### P-018 — Service-Layer Validation and Historical Registration Improvements

**Objective:** Improve event modification and registration-history behavior while preserving business rules.

**Prompt summary:**

Review event capacity modification and student registration-history behavior. Move business validation into services, ensure capacity cannot fall below confirmed registrations, promote eligible waiting-list participants when capacity becomes available, and preserve cancelled registrations in the student's history.

**AI-assisted output:**

- `events/services.py`
- `events/views.py`
- `events/forms.py`
- `registrations/selectors.py`
- `registrations/views.py`
- Related service and view tests.

**Human review:**

Event modification was handled through a service operation with transaction and locking considerations. Student registration history was updated to include cancelled records.

**Verification result:**

- Event service tests passed.
- Registration-history view test passed.
- These changes were subsequently included in the expanded full test suite.

### P-019 — Query Performance Optimization

**Objective:** Reduce unnecessary database queries in event listing and related student registration information.

**Prompt summary:**

Inspect the event listing and registration-related selectors for N+1 query problems. Optimize ORM access using appropriate annotations, subqueries, `select_related`, and `prefetch_related`. Add query-performance tests and compare observed query counts.

**AI-assisted output:**

- `events/selectors.py`
- `events/views.py`
- `events/tests/test_query_performance.py`
- Related query-performance tests.

**Human review:**

The event listing selector was optimized to retrieve related organizer and registration information more efficiently. Query-performance tests were added to prevent regressions.

**Verification result:**

For the measured event-listing scenario containing 10 events:

- Previous query count: 53
- Optimized query count: 4
- Reduction: approximately 92.45%

The measurement applies to the tested scenario and should not be interpreted as a universal query-count guarantee.

### P-020 — Login Rate Limiting with Django Axes

**Objective:** Improve authentication security by limiting repeated failed login attempts.

**Prompt summary:**

Integrate Django Axes into the Django authentication system. Configure a five-attempt failure limit, a 30-minute cool-off period, combined username and IP-address lockout identification, successful-login reset behavior, and an appropriate lockout response. Add dependency and migration support, then verify the behavior.

**AI-assisted output:**

- Updated `requirements.txt`.
- Updated `config/settings.py`.
- Django Axes integration.
- Related authentication and regression tests.

**Human review:**

The selected configuration uses the combination of username and IP address for lockout identification. A temporary local test account was used to verify the configured failed-attempt threshold and lockout behavior. The temporary test account and its access-attempt records were removed after verification.

**Verification result:**

- Django Axes migrations applied locally.
- Local lockout behavior tested.
- The full local test suite at that stage passed with 58 tests.
- Changes committed and pushed.
- Render deployment completed.
- Production migration logs confirmed Axes migrations were applied.
- Successful administrator login was verified after deployment.

Production lockout behavior itself was not independently tested. The 58-test result is historical and was superseded by the later 59-test result.

### P-021 — Production Security Configuration

**Objective:** Review and strengthen production security settings.

**Prompt summary:**

Review production environment variables and Django security configuration. Verify DEBUG, secret management, allowed hosts, trusted CSRF origins, HTTPS redirection, secure cookies, security response headers, and HSTS behavior.

**AI-assisted output:**

- Updated Django production security configuration.
- HSTS configuration.
- Related deployment and security verification steps.

**Human review:**

Production configuration was checked against the deployed Render service. HSTS was configured with a one-hour maximum age, without enabling subdomain inclusion or preload.

**Verification result:**

- Production DEBUG setting verified as disabled.
- HTTPS redirection verified.
- Secure cookie environment variables verified.
- Allowed hosts and trusted CSRF origins reviewed.
- HSTS and other security response headers observed in production HTTP response headers.
- Changes deployed successfully.

These checks do not constitute a complete independent penetration test or security audit.

### P-022 — Production Database Backup and Restore Verification

**Objective:** Create a fresh production PostgreSQL backup and verify that it can be restored into a separate database.

**Prompt summary:**

Create a PostgreSQL custom-format backup from the production database without using Render Shell. Transfer the backup to the local environment, inspect its archive contents, restore it into an isolated test database, inspect restored tables and records, and remove the temporary database after verification.

**AI-assisted output:**

- Production backup procedure using PostgreSQL tools inside the local Docker environment.
- Archive inspection procedure.
- Restore verification procedure.
- `.gitignore` update for the production backup file.

**Human review:**

The backup was handled as sensitive data and excluded from Git. The restore was performed into a separate database rather than overwriting the running application database.

**Verification result:**

- A fresh production backup was created after the latest production code deployment.
- PostgreSQL custom-format archive created successfully.
- Archive contents inspected successfully using `pg_restore --list`.
- Archive included tables, data, sequences, constraints, indexes, and foreign keys.
- Django Axes tables and their data were included in the archive.
- Backup transferred successfully from the Docker database container to the local Windows project directory.
- Restore into a separate local test database completed successfully.
- Restored tables and selected record counts were inspected.
- Temporary restore database was removed after verification.
- Backup file was excluded through `.gitignore` and verified with `git check-ignore`.

The production backup is sensitive and must remain outside version control.

### P-023 — Role-Specific Login Redirect

**Objective:** Ensure that successful authentication always redirects users to their role-specific dashboard.

**Prompt summary:**

Review the login flow and ensure that Student, Organizer, and Administrator accounts are redirected to their application dashboard after successful authentication. Prevent a `next` query parameter from overriding this application requirement. Add automated tests for all three roles.

**AI-assisted output:**

- `accounts/views.py`
- `accounts/urls.py`
- `accounts/test_views.py`

**Human review and corrections:**

A dedicated `DashboardLoginView` was introduced. Its `get_success_url()` method returns the URL for the role-aware dashboard.

The login route was connected to this view, and redirect tests were added for Student, Organizer, and Administrator accounts using a `next=/events/` parameter.

A syntax error in an import statement was discovered during the first deployment attempt. The trailing invalid character was removed, and the correction was committed separately.

**Verification result:**

- Login redirect tests added for all three roles.
- Corrective commit: `f0e6419`.
- GitHub Actions workflow for `f0e6419`: Successful.
- Render deployment for `f0e6419`: Live.
- Production administrator login manually tested.
- Successful login redirected to the administrator dashboard rather than the supplied `next` destination.
- Docker application container rebuilt successfully.
- `python manage.py check` completed without reported issues inside the application container.
- Full Docker-based test suite passed with 59 tests.

### P-024 — Mobile Screenshot and Git Ignore Review

**Objective:** Capture an initial mobile interface screenshot and ensure local or sensitive files are excluded from version control.

**Prompt summary:**

Review the event listing in a mobile-sized browser viewport. Save a representative screenshot for project documentation. Inspect `.gitignore` to ensure that environment files, local databases, production backups, and temporary files are not committed.

**AI-assisted output:**

- `docs/screenshots/mobile-events-list.png`
- `.gitignore`

**Human review:**

The Upcoming Events page was inspected in Chrome DevTools at a viewport size of 390 × 844.

The screenshot was saved as project documentation. The `.gitignore` configuration was updated and checked to ensure that sensitive production backups and local development files were excluded.

**Verification result:**

- Event listing visually inspected at 390 × 844.
- No horizontal overflow was observed in the inspected view.
- Screenshot saved and committed.
- Production backup exclusion verified using `git check-ignore`.
- Commit: `09cd7e9`.
- Changes pushed successfully to the `main` branch.
- Working tree reported clean after the commit.

The mobile review covers the inspected event listing only. It does not establish that every page or dashboard has been fully tested on mobile.

## 5. Human Review and Verification Policy

Every AI-assisted contribution must pass the following review process:

1. Compare the output with the instructor's requirements.
2. Review technical accuracy and architectural consistency.
3. Identify missing requirements and contradictory decisions.
4. Correct unsuitable or inaccurate suggestions.
5. Implement the accepted changes.
6. Execute relevant automated tests.
7. Review test results.
8. Update the traceability matrix.
9. Record significant corrections and decisions.

AI-generated code must never be accepted solely because it appears plausible or compiles successfully.

## 6. Known Areas Requiring Final Verification

| Area | Required Verification |
|---|---|
| Custom User model | Confirmed in the application configuration |
| Application roles | Exactly one application role per user |
| Duplicate prevention | Verify database and service-level protections |
| Capacity management | PostgreSQL transactions and row-locking behavior |
| Waitlist ordering | Deterministic FIFO ordering |
| Automatic promotion | Verify cancellation and promotion behavior |
| Event cancellation | Historical registration records preserved |
| Organizer ownership | Server-side ownership enforcement |
| Automated tests | Latest local full-suite result: 59 tests passed |
| PostgreSQL concurrency | Verify actual concurrent behavior with suitable tests |
| GitHub Actions | Latest independently verified successful workflow: `f0e6419`; check later workflow results before claiming newer verification |
| Security | Final security review and production configuration |
| Login rate limiting | Production lockout behavior has not been independently verified |
| User interface | Verify student, organizer, and admin workflows |
| Mobile interface | Initial event-listing review completed at 390 × 844; other pages remain outside that review |
| Event details | Verify remaining capacity and current user's registration status and waitlist position |
| Demo accounts | Provide verified test account instructions without exposing production credentials |
| Backup | Fresh production backup created and restored successfully in a separate local test database |
| Backup security | Keep production backups outside version control |
| Deployment | Public application and production smoke tests |
| Traceability | Map each instructor requirement to implementation and test evidence |

## 7. Recording Future AI-Assisted Changes

Future significant AI-assisted development tasks should be appended to this document.

Each new entry should contain:

- Prompt ID.
- Date, when known.
- Objective.
- Prompt summary or exact prompt where useful.
- Files created or modified.
- Human review and corrections.
- Tests executed.
- Verification result.

Recommended entry format:

### P-XXX — [Task Title]

**Date:** YYYY-MM-DD

**Objective:** [Purpose of the task]

**Prompt:** [Exact prompt or faithful summary]

**AI-assisted output:** [Files or code affected]

**Human review:** [Review findings and corrections]

**Verification:** [Commands, tests, and observed results]

**Status:** NOT_STARTED / IN_PROGRESS / VERIFIED / REJECTED

A status of VERIFIED may only be used when supporting evidence exists.

## 8. Current Project Status

At this documentation stage:

- Assignment requirements have been analyzed.
- Core engineering specifications and project documentation have been prepared.
- The Django application has been implemented.
- Authentication and role-based workflows have been developed.
- Registration and waiting-list services have been implemented.
- R1–R7 have corresponding automated test coverage.
- Query-performance optimization has been implemented and measured for the event-listing scenario.
- Django Axes has been integrated and deployed.
- Production HTTPS redirection and security response headers have been verified.
- Docker Compose local execution has been verified.
- Gunicorn startup and local HTTP response have been verified.
- A public Render deployment is available.
- A fresh production PostgreSQL backup has been created and successfully restored into an isolated local test database.
- A GitHub Actions workflow has been added to the repository.
- Role-specific login redirection has been implemented and manually verified for the production administrator account.
- An initial mobile screenshot of the event listing has been added to project documentation.

**Latest local test result:**

- Tests discovered: 59
- Tests passed: 59
- Failures: 0
- Environment: Docker application container with PostgreSQL
- Command: `docker exec campus_events_web python manage.py test`

**Latest independently verified CI result:**

- Workflow: Django CI
- Result: Successful
- Verified code commit: `f0e6419`

**Latest production code deployment verified:**

- Commit: `f0e6419`
- Render status: Live

**Latest repository commit:**

- Commit: `09cd7e9`
- Changes: Mobile screenshot and `.gitignore` updates.
- Push: Successful.
- Working tree: Clean after commit.

The repository commit `09cd7e9` must not be described as CI-verified unless its corresponding workflow has independently completed successfully.

**Remaining verification and preparation items:**

- Check the latest remote GitHub Actions result.
- Complete actual PostgreSQL concurrency verification with suitable concurrent tests.
- Complete final UI and acceptance-criteria review.
- Complete the requirements traceability review.
- Verify production login rate-limiting behavior if it can be tested safely.
- Complete final production smoke tests.
- Finalize demo account instructions without exposing production credentials.
- Prepare submission materials and the required demonstration video, if applicable.

The presence of a design document does not imply that its corresponding functionality has been implemented. Likewise, local verification does not imply successful public deployment.

## 9. AI Use Disclosure

Campus Events is an AI-assisted software engineering project.

AI tools have supported requirements analysis, documentation, architecture planning, implementation guidance, debugging, testing guidance, and development review.

AI-assisted contributions were reviewed and tested before acceptance into the project. The project developer remains responsible for the correctness, security, maintainability, and final quality of the submitted software.

---

**Document status:** AI-assisted development log

**Implementation status:** Core implementation completed; final verification and submission preparation remain in progress.