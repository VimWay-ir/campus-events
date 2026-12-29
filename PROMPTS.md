# AI-Assisted Development Log --- Campus Events

## 1. Purpose and Disclosure

This document records significant AI-assisted development activities for
Campus Events. It summarizes objectives, prompts, generated or modified
artifacts, human review, corrections, and verification evidence.

The prompt descriptions are faithful summaries of the work performed and
are not necessarily verbatim transcripts of every conversation.

AI tools supported the developer; they did not replace requirements
analysis, engineering judgment, testing, security review, or
responsibility for the final software. The developer reviewed and
accepted changes and remains responsible for the submitted application.

## 2. AI-Assisted Development Principles

1.  The instructor's specification is the primary source of truth.
2.  AI-generated output must be reviewed before acceptance.
3.  Architectural decisions require technical justification.
4.  Generated code must be tested before integration.
5.  Security-sensitive changes require additional review.
6.  Tools must not invent implementation or test results.
7.  Incorrect or unsuitable suggestions must be corrected.
8.  Verification claims must match observed evidence.
9.  The developer retains responsibility for the final system.

## 3. Tools

  -----------------------------------------------------------------------
  Tool                                Role in the workflow
  ----------------------------------- -----------------------------------
  ChatGPT                             Requirements analysis, architecture
                                      and documentation assistance, code
                                      guidance, debugging, and review.

  Windsurf                            AI-assisted development in the
                                      local editor, where used for the
                                      recorded tasks.

  Git                                 Version control and change history.

  GitHub                              Source hosting and collaboration.

  GitHub Actions                      Automated repository verification.

  Docker / Docker Compose             Reproducible local application and
                                      PostgreSQL environment.
  -----------------------------------------------------------------------

Only tools actually used for a particular task should be represented as
having contributed to that task. Tools merely considered or planned are
not evidence of completed work.

## 4. Prompt and Decision Log

### P-001 --- Assignment Analysis

**Objective:** Understand the instructor's specification and identify
mandatory deliverables.

**Prompt summary:** Analyze the supplied Campus Events assignment.
Extract functional and non-functional requirements, actors, business
rules, architecture, testing, deployment, documentation, grading
criteria, and submission requirements. Separate mandatory requirements
from optional enhancements.

**AI-assisted output:** Requirements analysis, role breakdown, R1--R7
identification, and an implementation/submission checklist.

**Human review:** The original assignment remains authoritative wherever
a conflict occurs.

**Verification:** Requirements were used as the baseline for project
planning and documentation.

### P-002 --- README Design

**Objective:** Create a professional project overview.

**Prompt summary:** Prepare a GitHub README describing the product,
features, roles, technology stack, architecture, setup, testing,
deployment, and project status.

**Output:** `README.md`.

**Human review:** Claims about implementation, test counts, CI, and
deployment were revised to distinguish current evidence from historical
results.

**Verification:** Repository presence and Markdown content are reviewed
against the implementation.

### P-003 --- AI Coding Instructions

**Objective:** Define engineering rules for AI-assisted changes.

**Prompt summary:** Document architecture, layer responsibilities,
business-rule ownership, database access, tests, security, and coding
standards.

**Output:** `AGENTS.md`.

**Human review:** The guidelines were aligned with the project's actual
Django, PostgreSQL, Docker, CI, and security approach.

**Verification:** Guidelines are intended to be checked against the
source code during future changes.

### P-004 --- Software Requirements Specification

**Objective:** Convert assignment requirements into a structured
specification.

**Prompt summary:** Define actors, functional and non-functional
requirements, business rules, acceptance expectations, and scope
boundaries.

**Output:** `SRS.md`.

**Human review:** The specification was treated as a working engineering
artifact, subordinate to the original assignment.

**Verification:** Requirements require reconciliation with implemented
behavior and the instructor's document.

### P-005 --- Business Rules Formalization

**Objective:** Define R1--R7 precisely.

**Prompt summary:** Formalize preconditions, expected behavior,
invariants, edge cases, transaction needs, and test scenarios for
capacity, waiting list, promotion, duplicate prevention, past-event
restrictions, capacity reduction, and cancelled-event history.

**Output:** Business-rule definitions and implementation/test guidance.

**Human review:** The rules were separated into explicit behaviors for
service implementation and regression testing.

**Verification:** Each rule has corresponding automated test coverage in
the project test suite.

### P-006 --- Acceptance Criteria

**Objective:** Define measurable acceptance conditions.

**Prompt summary:** Convert requirements and business rules into
identifiable acceptance criteria covering normal cases, invalid inputs,
authorization failures, concurrency, and deployment expectations.

**Output:** `ACCEPTANCE_CRITERIA.md` (where maintained in the
repository).

**Human review:** Planned criteria were distinguished from verified
outcomes.

**Verification:** Acceptance criteria should be mapped to implementation
and evidence before final submission.

### P-007 --- Requirements Traceability

**Objective:** Connect assignment requirements to implementation and
tests.

**Prompt summary:** Prepare a traceability matrix linking instructor
requirements, business rules, architecture, acceptance criteria, and
automated tests. Do not mark unimplemented items as verified.

**Output:** `TRACEABILITY_MATRIX.md` (where maintained in the
repository).

**Human review:** Implementation status and verification status were
treated as separate fields.

**Verification:** The matrix requires final reconciliation with the
assignment and current test suite.

### P-008 --- Architecture Design

**Objective:** Establish a maintainable application architecture.

**Prompt summary:** Design a modular Django architecture with
presentation, services, selectors, models, and infrastructure
responsibilities. Define domain entities, authorization boundaries,
transaction handling, concurrency control, and project structure.

**Output:** Architecture decisions and project-structure guidance.

**Human review:** The application uses a modular monolith, PostgreSQL, a
custom Django user model, and event-level locking for relevant
capacity-sensitive operations. Event cancellation was distinguished from
a student's registration cancellation so historical registration records
can be preserved.

**Verification:** The design was compared with the implemented Django
applications and layers.

### P-009 --- Testing Strategy

**Objective:** Plan automated verification.

**Prompt summary:** Cover R1--R7, authentication, role restrictions,
ownership, selectors, integration workflows, PostgreSQL concurrency, and
GitHub Actions.

**Output:** Test plan and test-development guidance.

**Human review:** PostgreSQL was selected for concurrency verification
because the application uses database row-level locking.

**Verification:** The full suite is executed in the Docker application
environment against PostgreSQL. The latest observed full-suite result is
recorded in Section 5.

### P-010 --- Security Specification

**Objective:** Define security controls and review scenarios.

**Prompt summary:** Review authentication, authorization, role
escalation, object-level access, input validation, injection risks, XSS,
CSRF, secrets, secure deployment, and security tests.

**Output:** Security review guidance and security-related implementation
tasks.

**Human review:** Server-side role checks, organizer ownership, and
separation of application roles from Django administrative flags were
emphasized.

**Verification:** Specific controls were reviewed and tested as
described in the project documentation. This does not constitute a
complete independent penetration test.

### P-011 --- Deployment Strategy

**Objective:** Establish local and production deployment procedures.

**Prompt summary:** Plan deployment of a Django/PostgreSQL application
using Docker Compose locally and Render in production. Address
environment variables, migrations, static files, sample accounts, CI,
smoke tests, and security.

**Output:** Deployment guidance and configuration changes.

**Human review:** Docker Compose is used for local development and
Render for public hosting.

**Verification:** Local container execution and public application
availability were checked. A public URL being reachable does not by
itself prove that every repository commit has been deployed.

### P-012 --- Django Application Implementation

**Objective:** Implement the core application.

**Prompt summary:** Build the accounts, events, and registrations
modules while separating models, views, forms, services, and selectors.

**Output:** Custom user and role model, event and registration models,
forms, views, URLs, selectors, services, templates, and tests.

**Human review:** Implementation was reviewed against requirements and
architectural responsibilities.

**Verification:** Application checks and automated tests were run during
development.

### P-013 --- Registration Services and Business Rules

**Objective:** Implement registration, cancellation, capacity, and
waiting-list behavior.

**Prompt summary:** Implement R1--R7 in the Service Layer. Use
transactions and event-level locking for capacity-sensitive operations.
Preserve registration history and promote waiting-list participants in
deterministic FIFO order.

**Output:** Registration and event service functions and associated
tests.

**Human review:** Event-first locking was used for relevant operations.
Confirmed, waitlisted, and cancelled states were treated distinctly.

**Verification:** Automated tests cover the business rules.
PostgreSQL-backed transaction-aware tests are used for
concurrency-sensitive scenarios; passing tests support the tested
scenarios rather than proving the absence of all possible races.

### P-014 --- Authentication, Authorization, and User Interface

**Objective:** Implement role-based access and primary workflows.

**Prompt summary:** Implement authentication, role-specific dashboards,
event discovery, organizer workflows, participant lists, and student
registration views. Enforce permissions on the server.

**Output:** Account and dashboard workflows, event and registration
views, templates, navigation, and permission tests.

**Human review:** Role and ownership checks were reviewed as server-side
responsibilities. Superuser behavior and role-specific dashboard routing
were also reviewed.

**Verification:** Automated tests and manual browser checks were used
for authentication, navigation, and access restrictions.

### P-015 --- Initial Automated Testing and Regression Verification

**Objective:** Build and improve automated regression coverage.

**Prompt summary:** Review business-rule coverage, authentication, role
restrictions, ownership, selectors, and PostgreSQL concurrency. Execute
the full suite and investigate failures.

**Output:** Test modules and business-rule, integration, and regression
test cases.

**Human review:** Failures and implementation behavior were investigated
before accepting changes.

**Historical verification:** An earlier full-suite execution passed 38
tests. This is a historical result and is not the current test count.

### P-016 --- Docker and Production-Style Local Execution

**Objective:** Prepare a reproducible containerized environment.

**Prompt summary:** Configure Docker Compose for Django and PostgreSQL,
environment-based settings, a production-capable WSGI server, and
static-file handling.

**Output:** Dockerfile, Docker Compose configuration, `.env.example`,
dependency updates, and Django settings.

**Human review and corrections:** Gunicorn was configured for
application serving, WhiteNoise for static assets, and environment
variables were reviewed to avoid committed secrets.

**Verification:** The Docker image built, application and database
containers started, migrations and Django checks were run, Gunicorn
startup was observed in container logs, and the local HTTP endpoint
returned the expected response.

### P-017 --- Continuous Integration

**Objective:** Automate repository verification.

**Prompt summary:** Configure GitHub Actions to run Django tests against
PostgreSQL on pushes and pull requests targeting `main`.

**Output:** `.github/workflows/django-ci.yml`.

**Human review:** The workflow was reviewed for PostgreSQL service
configuration, Python version, dependency installation, database
settings, and test command.

**Verification history:** An earlier successful CI run was associated
with commit `f0e6419`. The latest separately verified CI result is
recorded in Section 5 and must be associated with its exact SHA.

### P-018 --- Service-Layer Validation and Registration History

**Objective:** Improve event modification and historical registration
behavior.

**Prompt summary:** Move event-capacity validation into services,
prevent capacity reduction below confirmed registrations, promote
eligible waiting-list participants when capacity becomes available, and
preserve cancelled registrations in student history.

**Output:** Changes to event services, forms, views, registration
selectors, and related tests.

**Human review:** Event modification was handled through a service
operation with transaction and locking considerations. Student history
was updated to include cancelled records.

**Verification:** Relevant service and view tests passed and were
included in later full-suite runs.

### P-019 --- Query Performance Optimization

**Objective:** Reduce unnecessary database queries.

**Prompt summary:** Inspect event and registration selectors for N+1
query problems. Optimize ORM access using annotations, subqueries,
`select_related`, and `prefetch_related`. Add query-performance tests.

**Output:** Selector and view changes and query-performance tests.

**Human review:** Related organizer and registration data were retrieved
more efficiently.

**Verification:** In the tested event-listing scenario with 10 events,
the measured query count decreased from 53 to 4. This result applies to
that scenario only.

### P-020 --- Login Rate Limiting with Django Axes

**Objective:** Protect authentication against repeated failed login
attempts.

**Prompt summary:** Integrate Django Axes with a five-attempt limit, a
30-minute cool-off period, combined username/IP identification,
successful-login reset behavior, and a lockout response. Add migrations
and tests.

**Output:** Dependency and settings updates, Axes integration, and
related tests.

**Human review:** A temporary local account was used to verify the
configured lockout behavior. Temporary test data was removed after
verification.

**Verification:** Axes migrations were applied locally and in
production. Local lockout behavior was tested. Production administrator
login was verified after deployment, but production lockout behavior was
not independently tested.

### P-021 --- Production Security Configuration

**Objective:** Review and strengthen production security settings.

**Prompt summary:** Verify DEBUG, secret management, allowed hosts,
trusted CSRF origins, HTTPS redirection, secure cookies, security
headers, and HSTS.

**Output:** Production security configuration and deployment
verification steps.

**Human review:** Production settings were checked against the deployed
Render service. HSTS was configured with a one-hour maximum age;
subdomain inclusion and preload were not enabled.

**Verification:** Production DEBUG was confirmed disabled; HTTPS
redirection, secure-cookie settings, allowed hosts, trusted CSRF
origins, HSTS, and other response headers were reviewed. These checks
are not a complete penetration test.

### P-022 --- Production Database Backup and Restore Verification

**Objective:** Verify that a production PostgreSQL backup can be
restored safely.

**Prompt summary:** Create a custom-format backup without using Render
Shell, transfer it locally, inspect it, restore it into an isolated
database, inspect tables and records, and remove the temporary database.

**Output:** Backup, archive-inspection, restore-verification procedures,
and `.gitignore` update.

**Human review:** The backup was treated as sensitive. Restore
verification used a separate local database and did not overwrite
production.

**Verification:** The archive was created, inspected with
`pg_restore --list`, restored into a separate test database, and checked
for tables and selected records. The temporary database was removed. The
backup was excluded from Git and verified with `git check-ignore`.

### P-023 --- Role-Specific Login Redirect

**Objective:** Ensure successful authentication leads to the correct
role dashboard.

**Prompt summary:** Ensure Student, Organizer, and Administrator
accounts are redirected to their role-specific dashboard and that a
`next` parameter cannot override this behavior. Add tests for all roles.

**Output:** Login view, URL, and redirect tests.

**Human review and corrections:** A dedicated dashboard-aware login view
was introduced. An invalid trailing character in an import statement was
discovered during an earlier deployment attempt and corrected.

**Verification history:** Redirect tests were added for all three roles.
The corrective implementation was included in commit `f0e6419`, whose
GitHub Actions run succeeded and whose Render deployment was verified as
live at that time. Production administrator login and role-specific
redirection were manually checked.

### P-024 --- Mobile Screenshot and Git Ignore Review

**Objective:** Capture an initial mobile interface screenshot and
protect local or sensitive files from version control.

**Prompt summary:** Inspect the event listing at a mobile viewport and
review `.gitignore` for environment files, local databases, production
backups, and temporary files.

**Output:** `docs/screenshots/mobile-events-list.png` and `.gitignore`
updates.

**Human review:** The Upcoming Events page was inspected at 390 × 844 in
Chrome DevTools. The review was limited to that inspected page and
viewport.

**Verification history:** The screenshot and ignore-file changes were
committed in an earlier commit. Production backup exclusion was checked
with `git check-ignore`. This entry is retained as historical
development evidence; it is not the latest repository state.

### P-025 --- Waiting-List Position and Concurrency-Test Improvement

**Date:** 2026-12-29

**Objective:** Show each student's current waiting-list position and
improve the concurrency test's thread setup.

**Prompt summary:** Extend the student registration selector to annotate
a deterministic FIFO waiting-list position using registration creation
time and primary key as a tie-breaker. Display the position on the My
Registrations page. Add a view test that checks the displayed position
and verifies that the remaining student's position changes after an
earlier waiting-list registration is cancelled. Review the concurrent
registration test so worker threads retrieve users by primary key rather
than sharing model instances created in the main thread.

**AI-assisted output:**

-   `registrations/selectors.py`
-   `registrations/templates/registrations/my_registrations.html`
-   `registrations/tests/test_views.py`
-   `registrations/tests/test_concurrency.py`

**Human review:** The selector uses a correlated subquery and
conditional annotation to calculate the position for waitlisted
registrations. The template displays the position only when available.
The view test verifies an initial position of `#2`, cancels the earlier
queue entry, and verifies the remaining registration moves to position
`1`. The concurrency test passes user IDs to worker threads and
retrieves each user inside its thread.

**Verification result:**

-   Targeted My Registrations tests: 2 passed.
-   Full Docker/PostgreSQL test suite: 60 tests passed, 0 failures.
-   `git diff --check`: no whitespace errors reported.
-   Commit: `7f86269` ---
    `Add waitlist position tracking and improve concurrency tests`.
-   Push to `origin/main`: successful.
-   GitHub Actions for commit `7f86269`: successful, as confirmed by the
    project maintainer.

The successful local test and CI results verify the tested code. They do
not, by themselves, identify the exact commit currently deployed to
production.

## 5. Latest Verification Snapshot

The following snapshot reflects the latest results reported during the
final verification work on 2026-12-29.

### Local automated tests

-   Command: `docker exec campus_events_web python manage.py test`
-   Environment: Docker application container with PostgreSQL.
-   Tests discovered: 60.
-   Tests passed: 60.
-   Failures: 0.
-   Result: Successful.

### Git and CI

-   Branch: `main`.
-   Latest commit: `7f86269`.
-   Commit message:
    `Add waitlist position tracking and improve concurrency tests`.
-   Push to `origin/main`: successful.
-   GitHub Actions for `7f86269`: successful.
-   After removal of an accidental untracked file, the working tree was
    reported as resolved by the developer.

### Production

-   Public URL: https://campus-events-352i.onrender.com
-   Site availability: confirmed by the developer.
-   Earlier production deployment of commit `f0e6419`: verified as live.
-   Do not state that `7f86269` is the deployed production commit unless
    the Render deployment record or an equivalent reliable check
    confirms it.
-   Core production role and registration workflows were manually
    smoke-tested in the earlier production verification process.
-   Production Axes lockout behavior has not been independently tested.

## 6. Known Limitations and Remaining Submission Work

  -----------------------------------------------------------------------
  Area                                Current evidence / remaining action
  ----------------------------------- -----------------------------------
  Core application                    Implemented; local suite and CI are
                                      successful.

  R1--R7                              Automated test coverage exists;
                                      retain the exact test evidence.

  Waiting-list position               Implemented and covered by a view
                                      test; current full suite passes.

  PostgreSQL concurrency              A concurrent registration test is
                                      included and the full suite passes.
                                      This does not prove all possible
                                      concurrency scenarios.

  Authentication and authorization    Automated and manual checks have
                                      been performed; preserve evidence
                                      for the demonstration.

  Login rate limiting                 Local lockout behavior tested;
                                      production lockout behavior not
                                      independently tested.

  Production deployment               Public site availability confirmed;
                                      exact deployed SHA should be
                                      checked before claiming the latest
                                      commit is live.

  Mobile interface                    Initial event-listing inspection at
                                      390 × 844; this is not a full
                                      mobile audit of every page.

  Persian / English interface         Do not claim complete bilingual
                                      coverage unless all required
                                      layouts and language-selection
                                      behavior are implemented and
                                      verified.

  Demo accounts                       Provide safe instructions; do not
                                      publish production passwords in
                                      public documentation.

  Requirements traceability           Reconcile each instructor
                                      requirement with implementation and
                                      test evidence.

  Instructor repository access        Obtain the instructor's GitHub
                                      username and grant the minimum
                                      required repository permission.

  Submission                          Confirm LMS instructions,
                                      repository URL, live URL, and any
                                      required presentation or
                                      demonstration deliverable.
  -----------------------------------------------------------------------

## 7. Recording Future AI-Assisted Changes

Append significant future tasks using this format:

### P-XXX --- \[Task Title\]

**Date:** YYYY-MM-DD

**Objective:** \[Purpose\]

**Prompt summary:** \[Exact prompt or faithful summary\]

**AI-assisted output:** \[Files or artifacts\]

**Human review:** \[Findings and corrections\]

**Verification:** \[Commands, environment, and observed results\]

**Status:** NOT_STARTED / IN_PROGRESS / VERIFIED / REJECTED

Use `VERIFIED` only when supporting evidence exists. Keep historical
results clearly labeled as historical.

## 8. AI Use Disclosure

Campus Events is an AI-assisted software engineering project. AI tools
supported requirements analysis, documentation, architecture planning,
implementation guidance, debugging, testing guidance, and development
review.

AI-assisted contributions were reviewed and tested before acceptance.
The developer remains responsible for the correctness, security,
maintainability, and final quality of the submitted software.

------------------------------------------------------------------------

**Document status:** AI-assisted development log\
**Latest recorded code commit:** `7f86269`\
**Latest recorded local full-suite result:** 60 passed, 0 failed\
**Latest recorded CI result:** Successful for `7f86269`
