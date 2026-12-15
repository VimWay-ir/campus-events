# Requirements Traceability Matrix (RTM)

## Campus Events

**Document Version:** 1.1
**Status:** Implementation and Verification Tracking
**Related Documents:** `SRS.md`, `BUSINESS_RULES.md`, `ACCEPTANCE_CRITERIA.md`, `ARCHITECTURE.md`

---

## 1. Purpose

This document establishes traceability between instructor requirements, software requirements, architectural components, implementation modules, and verification tests.

Its objectives are to:

- Ensure that every mandatory requirement is addressed.
- Map each business rule to its implementation and automated tests.
- Identify incomplete or insufficiently verified requirements.
- Provide objective evidence of implementation and testing progress.
- Support final project review and submission.

This matrix is a living document and must be updated whenever implementation, testing, or project requirements change.

## 2. Traceability Model

Each requirement follows this verification chain:

**Source Requirement → Requirement ID → Architecture Component → Implementation Module → Test Case → Verification Status**

### Verification Status Definitions

| Status | Meaning |
|---|---|
| NOT_STARTED | Implementation and verification have not started. |
| IN_PROGRESS | Implementation or verification is underway. |
| IMPLEMENTED | Implementation exists, but required verification is incomplete. |
| VERIFIED | Required implementation and verification evidence are available and successful. |
| BLOCKED | Progress is blocked by an unresolved dependency or issue. |
| DEFERRED | Explicitly postponed with a documented reason. |

A test's existence alone does not establish that a requirement is VERIFIED. Verification requires successful execution and sufficient coverage of the requirement.

---

## 3. Instructor Requirement Traceability

| Source | Requirement | Implementation Module | Verification Evidence | Status |
|---|---|---|---|---|
| Assignment | Student event discovery | `events/selectors.py`, `events/views.py` | `events/tests/test_selectors.py`, `events/tests/test_views.py` | VERIFIED |
| Assignment | Event search by title | `events/selectors.py` | `events/tests/test_selectors.py` | VERIFIED |
| Assignment | Category filtering | `events/selectors.py` | `events/tests/test_selectors.py` | VERIFIED |
| Assignment | Display remaining capacity | Event selectors and templates | UI verification required | IN_PROGRESS |
| Assignment | Event details and current student status | Event views and templates | UI verification required | IN_PROGRESS |
| Assignment | Student registration | `registrations/services.py` | `registrations/tests/test_services.py` | VERIFIED |
| Assignment | Student cancellation | `registrations/services.py` | `registrations/tests/test_services.py` | VERIFIED |
| Assignment | Registration status and history | `registrations/selectors.py` | UI and history verification required | IN_PROGRESS |
| Assignment | Waiting-list position | Registration selectors and templates | UI verification required | IN_PROGRESS |
| Assignment | Organizer creates events | `events/views.py`, `events/forms.py` | `events/tests/test_views.py` | VERIFIED |
| Assignment | Organizer edits own events | `events/views.py`, `events/forms.py` | `events/tests/test_views.py` | VERIFIED |
| Assignment | Organizer cancels own events | `events/services.py`, `events/views.py` | `events/tests/test_views.py` | VERIFIED |
| Assignment | Organizer views participants | `events/views.py`, registration selectors | `events/tests/test_views.py` | IN_PROGRESS |
| Assignment | Organizer views confirmed participants and ordered waiting list | Registration selectors and templates | Functional/UI verification required | IN_PROGRESS |
| Assignment | Administrator manages users | Django Admin and accounts configuration | Manual verification performed | IMPLEMENTED |
| Assignment | Administrator grants Organizer role | Django Admin and custom User model | Manual verification performed | IMPLEMENTED |
| Assignment | Authentication | Django authentication and `accounts/views.py` | `accounts/test_views.py` | VERIFIED |
| Assignment | Exactly one application role per user | `accounts/models.py` | Model and role tests | IMPLEMENTED |
| Assignment | Role-based access control | `accounts/decorators.py` | `accounts/tests/test_decorators.py` | VERIFIED |
| Assignment | Modular architecture and separation of concerns | `accounts/`, `events/`, `registrations/` | Architecture review | IMPLEMENTED |
| Assignment | Service Layer for business rules | `events/services.py`, `registrations/services.py` | Service tests | VERIFIED |
| Assignment | Automated tests for R1–R7 | Django Test Framework | Registration and event test modules | IN_PROGRESS |
| Assignment | Authentication and authorization tests | Accounts application | Accounts test modules | VERIFIED |
| Assignment | Organizer ownership restrictions | `events/views.py` | `events/tests/test_views.py` | VERIFIED |
| Assignment | Duplicate registration prevention | `registrations/services.py`, database constraint | `registrations/tests/test_services.py` | VERIFIED |
| Assignment | Concurrent registration safety | `registrations/services.py`, PostgreSQL | `registrations/tests/test_concurrency.py` | VERIFIED |
| Assignment | Automatic waiting-list promotion | `registrations/services.py` | `registrations/tests/test_services.py` | VERIFIED |
| Assignment | GitHub Actions CI | `.github/workflows/` | Remote workflow result must be checked | IMPLEMENTED |
| Assignment | README documentation | `README.md` | Documentation review | IMPLEMENTED |
| Assignment | AI coding instructions | `AGENTS.md` | Documentation review | IMPLEMENTED |
| Assignment | AI prompt evidence | `PROMPTS.md` | Documentation review | IMPLEMENTED |
| Assignment | Online deployment | Docker and deployment configuration | Public deployment not completed | IN_PROGRESS |
| Assignment | Sample data and test accounts | README and application data | Demo account placeholders remain | IN_PROGRESS |
| Assignment | Secure environment configuration | `config/settings.py`, `.env.example`, `.gitignore` | Configuration review | IMPLEMENTED |

---

## 4. Business Rule Traceability

The following table maps the seven mandatory business rules to the actual service operations and test modules.

| Rule | Business Requirement | Actual Implementation | Actual Test Module | Test Evidence | Status |
|---|---|---|---|---|---|
| R1 | Confirmed registrations never exceed event capacity | `register_for_event()` | `registrations/tests/test_services.py` | `test_confirmed_registrations_never_exceed_event_capacity` | VERIFIED |
| R1 | Capacity remains protected under concurrent registrations | `register_for_event()` with transaction and event locking | `registrations/tests/test_concurrency.py` | `test_concurrent_registrations_never_exceed_capacity` | VERIFIED |
| R2 | Full events add new registrations to the waiting list | `register_for_event()` | `registrations/tests/test_services.py` | `test_registration_is_waitlisted_when_event_is_full`, `test_new_waitlisted_students_are_added_to_queue_in_order` | VERIFIED |
| R3 | Cancelling a confirmed registration promotes the first eligible waiting participant | `cancel_registration()` | `registrations/tests/test_services.py` | `test_first_waitlisted_student_is_promoted_after_cancellation`, `test_waitlist_promotion_follows_fifo_order` | VERIFIED |
| R4 | Duplicate active registrations are rejected | `register_for_event()` and database constraint | `registrations/tests/test_services.py` | `test_duplicate_active_registration_is_rejected` | VERIFIED |
| R4 | A student may register again after cancellation | `register_for_event()` | `registrations/tests/test_services.py` | `test_student_can_register_again_after_cancellation` | VERIFIED |
| R5 | Registration is forbidden after event start | `register_for_event()` | `registrations/tests/test_services.py` | `test_registration_is_rejected_after_event_starts` | VERIFIED |
| R5 | Cancellation is forbidden after event start | `cancel_registration()` | `registrations/tests/test_services.py` | `test_cancellation_is_rejected_after_event_starts` | VERIFIED |
| R6 | Capacity cannot be reduced below the confirmed registration count | `event_update` view and capacity validation | `events/tests/test_views.py` | `test_organizer_cannot_reduce_capacity_below_confirmed_count` | VERIFIED |
| R7 | Cancelled events are hidden from the public event list | `get_public_upcoming_events()` | `events/tests/test_views.py` | `test_cancelled_event_is_not_shown_in_public_list` | VERIFIED |
| R7 | Cancelled registrations remain visible in student history | Registration selectors and student history view | History test not yet identified | Additional verification required | IN_PROGRESS |

**Important:** R7 is not fully verified until preservation and display of cancelled registrations in student history are confirmed.

---

## 5. Additional Registration and Waiting-List Verification

| Verification Objective | Actual Test | Test Module | Status |
|---|---|---|---|
| Registration enters waiting list when event is full | `test_registration_is_waitlisted_when_event_is_full` | `registrations/tests/test_services.py` | VERIFIED |
| Duplicate active registration is rejected | `test_duplicate_active_registration_is_rejected` | `registrations/tests/test_services.py` | VERIFIED |
| First waiting participant is promoted after cancellation | `test_first_waitlisted_student_is_promoted_after_cancellation` | `registrations/tests/test_services.py` | VERIFIED |
| Registration after event start is rejected | `test_registration_is_rejected_after_event_starts` | `registrations/tests/test_services.py` | VERIFIED |
| Cancellation after event start is rejected | `test_cancellation_is_rejected_after_event_starts` | `registrations/tests/test_services.py` | VERIFIED |
| Re-registration after cancellation is allowed | `test_student_can_register_again_after_cancellation` | `registrations/tests/test_services.py` | VERIFIED |
| Waiting-list promotion follows FIFO order | `test_waitlist_promotion_follows_fifo_order` | `registrations/tests/test_services.py` | VERIFIED |
| New waiting participants are queued in order | `test_new_waitlisted_students_are_added_to_queue_in_order` | `registrations/tests/test_services.py` | VERIFIED |
| Confirmed registrations never exceed capacity | `test_confirmed_registrations_never_exceed_event_capacity` | `registrations/tests/test_services.py` | VERIFIED |
| Concurrent registrations never exceed capacity | `test_concurrent_registrations_never_exceed_capacity` | `registrations/tests/test_concurrency.py` | VERIFIED |

---

## 6. Actual Test Suite Structure

The project uses Django's built-in Test Framework.

The actual test modules currently identified are:

| Application | Test Module | Main Responsibility |
|---|---|---|
| Accounts | `accounts/test_views.py` | Authentication and account views |
| Accounts | `accounts/tests/test_decorators.py` | Role-based access control |
| Events | `events/tests/test_selectors.py` | Event queries, discovery, filtering |
| Events | `events/tests/test_services.py` | Event service operations |
| Events | `events/tests/test_views.py` | Event views, permissions, ownership, capacity |
| Registrations | `registrations/tests/test_services.py` | Registration, cancellation, waiting list, business rules |
| Registrations | `registrations/tests/test_concurrency.py` | Concurrent registration and capacity safety |

### Test Execution

Run the complete test suite:

```powershell
python manage.py test
```

The latest recorded local full-suite result:

```text
Found 38 test(s).
System check identified no issues.
Ran 38 tests.
OK
```

**Environment:** PostgreSQL.

The concurrency test must be executed against PostgreSQL because the implementation relies on database transaction locking.

---

## 7. Architecture Traceability

| Architecture Component | Responsibilities | Actual Location | Status |
|---|---|---|---|
| User Model | Identity, role, account data | `accounts/models.py` | IMPLEMENTED |
| Event Model | Event information, capacity, ownership, cancellation state | `events/models.py` | IMPLEMENTED |
| Registration Model | Student-event relationship and registration state | `registrations/models.py` | IMPLEMENTED |
| Authentication | Signup, login, logout | `accounts/` | IMPLEMENTED |
| Authorization | Role and access enforcement | `accounts/decorators.py` | IMPLEMENTED |
| Event Services | Event cancellation and related business operations | `events/services.py` | IMPLEMENTED |
| Registration Services | Registration, cancellation, promotion | `registrations/services.py` | IMPLEMENTED |
| Event Selectors | Event listing and filtering | `events/selectors.py` | IMPLEMENTED |
| Registration Selectors | Student registration history and status queries | `registrations/selectors.py` | IMPLEMENTED |
| Forms | Input validation | `events/forms.py` and relevant app forms | IMPLEMENTED |
| Views | HTTP request handling and responses | `views.py` in relevant applications | IMPLEMENTED |
| Templates | User interface and presentation | Application `templates/` directories | IMPLEMENTED |
| Database Constraints | Uniqueness and data integrity | Model constraints and migrations | IMPLEMENTED |
| Transaction Management | Safe concurrent registration | `registrations/services.py` | IMPLEMENTED |
| CI Pipeline | Automated test execution | `.github/workflows/` | IMPLEMENTED |

The application follows a modular monolithic structure using Django's Model-View-Template pattern, supplemented by service and selector layers.

---

## 8. Cross-Cutting Verification Requirements

| Verification Area | Required Evidence | Current Status |
|---|---|---|
| Server-side authorization | Role and ownership tests | VERIFIED |
| Database integrity | Model constraints and migration checks | IMPLEMENTED |
| Transaction safety | Atomic service operations and PostgreSQL locking | VERIFIED |
| Concurrency | PostgreSQL concurrent registration test | VERIFIED |
| Error handling | Rejected-operation tests | VERIFIED |
| Timezone correctness | Time-boundary tests and timezone-aware datetimes | IMPLEMENTED |
| Data history | Cancelled registration history verification | IN_PROGRESS |
| CI reproducibility | Successful remote GitHub Actions execution | IN_PROGRESS |
| Deployment security | Production environment and HTTPS review | IN_PROGRESS |
| Responsive interface | Browser verification on desktop and mobile sizes | IN_PROGRESS |

---

## 9. Documentation Traceability

| Document | Purpose | Current Status |
|---|---|---|
| `README.md` | Overview, setup, usage, tests, demo accounts | CREATED - demo account placeholders remain |
| `AGENTS.md` | AI coding and engineering instructions | CREATED - revised version prepared |
| `SRS.md` | Functional and non-functional requirements | CREATED |
| `BUSINESS_RULES.md` | Mandatory business logic | CREATED |
| `ACCEPTANCE_CRITERIA.md` | Verifiable acceptance conditions | CREATED |
| `TRACEABILITY_MATRIX.md` | Requirement-to-test traceability | UPDATED - verification ongoing |
| `ARCHITECTURE.md` | System architecture | CREATED |
| `TESTING_STRATEGY.md` | Test levels and execution strategy | VERIFY DOCUMENT CONTENT |
| `SECURITY.md` | Security controls and threat considerations | VERIFY DOCUMENT CONTENT |
| `DEPLOYMENT.md` | Deployment and configuration instructions | VERIFY DOCUMENT CONTENT |
| `PROMPTS.md` | Chronological evidence of AI-assisted development | CREATED - revised version prepared |

Document creation does not automatically mean every described requirement has been implemented or verified.

---

## 10. CI and Deployment Traceability

| Requirement | Implementation | Verification Evidence | Status |
|---|---|---|---|
| GitHub Actions workflow exists | `.github/workflows/` | Workflow file committed and pushed | IMPLEMENTED |
| Automated tests run in CI | GitHub Actions with PostgreSQL | Successful remote Actions run must be confirmed | IN_PROGRESS |
| Docker image builds | `Dockerfile` | Local Docker build successful | VERIFIED |
| Docker Compose starts services | `docker-compose.yml` | Web and database containers started successfully | VERIFIED |
| Production application server | Gunicorn | Container logs confirm Gunicorn startup | VERIFIED |
| Static file collection | WhiteNoise and `collectstatic` | Static files collected successfully | VERIFIED |
| Online deployment | Production hosting configuration | Not yet deployed | IN_PROGRESS |
| Demo accounts | README | Placeholder credentials remain | IN_PROGRESS |

---

## 11. Traceability Maintenance Rules

1. Every new requirement must receive a unique identifier.
2. Every mandatory requirement must map to an implementation component.
3. Every critical business rule must map to at least one automated test.
4. Test references must use actual test modules and descriptive test names.
5. Test results must be based on actual execution.
6. A requirement must not be marked VERIFIED merely because its code exists.
7. Failed or skipped tests must not be reported as successful verification.
8. Any requirement change must be reflected in the SRS and relevant acceptance criteria.
9. Implementation paths may change, but requirement identifiers should remain stable.
10. Deferred requirements must have an explicit reason.
11. UI requirements require browser verification in addition to backend tests when appropriate.
12. CI verification requires a successful remote GitHub Actions execution, not merely a workflow file.

---

## 12. Project Completion Gate

Before final submission, verify all of the following:

- [ ] Every mandatory instructor requirement is mapped.
- [ ] All required event discovery and detail features are verified.
- [ ] Remaining capacity is displayed correctly.
- [ ] Student registration status and waiting-list position are displayed correctly.
- [ ] Organizer participant lists and ordered waiting lists are verified.
- [ ] R1 through R7 have sufficient automated verification.
- [ ] Cancelled registrations remain visible in student history.
- [ ] Role-based access and organizer ownership are verified.
- [ ] PostgreSQL concurrency tests pass.
- [ ] GitHub Actions completes successfully.
- [ ] Online deployment is accessible to the instructor.
- [ ] Sample data and working test accounts are available.
- [ ] README, AGENTS, PROMPTS, and supporting documents are complete.
- [ ] Production security settings are reviewed.
- [ ] Desktop and mobile interface behavior is verified.
- [ ] No unresolved critical defect violates assignment requirements.

---

**End of Document**