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

## 3. AI Tools

| Tool | Intended Purpose |
|---|---|
| ChatGPT | Requirements analysis, architecture design, documentation, code assistance, debugging, and review |
| Windsurf | AI-assisted development within the local code editor |
| GitHub | Source control, change history, and repository hosting |
| GitHub Actions | Automated repository verification |

Only tools actually used during the project should be retained in the final tool list. Their use must be distinguished from tools merely considered or planned.

## 4. Prompt and Decision Log

The following entries summarize the key AI-assisted activities in chronological order.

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

The README structure and content were refined to balance completeness and readability.

**Verification:** Repository presence and rendered Markdown can be checked on GitHub. Setup instructions must match the final implementation.

### P-003 — AI Coding Instructions

**Objective:** Define engineering rules for AI coding agents.

**Prompt summary:**

Create root-level AI development instructions defining the project architecture, layer responsibilities, business-rule ownership, database-access restrictions, testing expectations, security requirements, and coding standards.

**AI-assisted output:**

- `AGENTS.md`

**Human review:**

The instructions establish service-layer ownership of R1–R7 and prohibit business workflows in views and templates.

**Verification:** The instructions must remain consistent with the actual source code.

### P-004 — Software Requirements Specification

**Objective:** Transform assignment requirements into a structured software specification.

**Prompt summary:**

Produce a Software Requirements Specification for Campus Events, including actors, functional requirements, non-functional requirements, business rules, acceptance expectations, and scope boundaries.

**AI-assisted output:**

- `SRS.md`

**Human review:**

The specification covers the required roles, authentication, event management, registration, waitlist, participant lists, and interface requirements.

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

Hosting providers are treated as candidates until their availability, database persistence, and deployment behavior are verified.

**Verification:** Local containerized execution was verified. Public production deployment remains a separate task.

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

The implementation uses an event-first locking order for registration operations. Confirmed registrations, waitlisted registrations, and cancelled registrations are treated as distinct states.

**Verification:** Automated tests cover the business rules, including registration capacity, duplicate prevention, cancellation, and waitlist promotion. PostgreSQL is used for concurrency-sensitive tests.

### P-014 — Authentication, Authorization, and User Interface

**Objective:** Implement role-based access and the principal user workflows.

**Prompt summary:**

Review and implement authentication, role-specific dashboards, event discovery, organizer workflows, participant lists, and student registration views. Enforce permissions on the server side.

**AI-assisted output:**

- Account and dashboard workflows.
- Event listing and organizer views.
- Student registration views.
- Related templates and navigation updates.

**Human review:**

Role checks and ownership checks were reviewed as server-side responsibilities. Navigation improvements were checked in the running application.

**Verification:** Authentication and authorization tests were included in the automated suite. Dashboard navigation was manually checked in the browser.

### P-015 — Automated Testing and Regression Verification

**Objective:** Verify application behavior through automated tests.

**Prompt summary:**

Review the test suite for business-rule coverage, authentication, role restrictions, ownership, selectors, and PostgreSQL concurrency. Execute the complete suite and investigate failures.

**AI-assisted output:**

- Application test modules.
- Business-rule and integration test cases.
- Concurrency test coverage.

**Human review:**

Test failures and implementation behavior were reviewed before accepting the results.

**Verification result:**

The latest recorded local full-suite execution completed successfully:

- Tests discovered: 38
- Tests passed: 38
- Failures: 0
- Database: PostgreSQL

The result applies to the recorded execution and does not automatically establish that every future code revision has passed.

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

**Verification:** The workflow was added to the repository. Its latest remote GitHub Actions result must be checked in the GitHub Actions interface before final submission.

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
| Duplicate prevention | Database constraint for active registrations |
| Capacity management | PostgreSQL transactions and row locking |
| Waitlist ordering | Deterministic FIFO ordering |
| Automatic promotion | Atomic cancellation and promotion |
| Event cancellation | Historical registration records preserved |
| Organizer ownership | Server-side ownership enforcement |
| Automated tests | Full suite and required test evidence |
| GitHub Actions | Successful remote workflow execution |
| Security | Final security review and production configuration |
| User interface | Verify all required student, organizer, and admin workflows |
| Event details | Verify remaining capacity and current user's registration status and waitlist position |
| Demo accounts | Replace README placeholders with verified test account instructions |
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
- The core engineering specifications and project documentation have been prepared.
- The Django application has been implemented.
- Authentication and role-based workflows have been developed.
- Registration and waitlist services have been implemented.
- The R1–R7 business rules have corresponding automated test coverage.
- The latest recorded local full test run completed with 38 passing tests.
- Docker Compose local execution has been verified.
- Gunicorn startup and local HTTP response have been verified.
- A GitHub Actions workflow has been added to the repository.

The following items still require final verification or completion:

- Remote GitHub Actions execution result.
- Final UI and acceptance-criteria review.
- Completion of demo account documentation.
- Final requirements traceability review.
- Production security review.
- Public deployment and production smoke tests, or the required local execution video if public deployment is not available.

The presence of a design document does not imply that its corresponding functionality has been implemented. Likewise, local verification does not imply successful public deployment.

## 9. AI Use Disclosure

Campus Events is an AI-assisted software engineering project.

AI tools have supported requirements analysis, documentation, architecture planning, implementation guidance, debugging, testing guidance, and development review.

AI-assisted contributions were reviewed and tested before acceptance into the project. The project developer remains responsible for the correctness, security, maintainability, and final quality of the submitted software.

---

**Document status:** AI-assisted development log

**Implementation status:** Core implementation completed; final verification and deployment preparation remain in progress.
