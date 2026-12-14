# Requirements Traceability Matrix (RTM)

## Campus Events

**Document Version:** 1.0  
**Status:** Baseline  
**Related Documents:** `SRS.md`, `BUSINESS_RULES.md`, `ACCEPTANCE_CRITERIA.md`

---

## 1. Purpose

This document establishes traceability between the university project requirements, software requirements, architectural components, planned implementation modules, and verification tests.

Its primary purpose is to ensure that:

- Every mandatory requirement is implemented.
- Every business rule is verified.
- Every critical feature has an identifiable test.
- No instructor requirement is overlooked.
- Implementation progress can be objectively evaluated.

This matrix is a living document and must be updated throughout development.

## 2. Traceability Model

Each requirement follows this verification chain:

**Source Requirement → Requirement ID → Architecture Component → Implementation Module → Test Case → Verification Status**

### Verification Status Definitions

| Status | Meaning |
|---|---|
| NOT_STARTED | No implementation or verification has started. |
| IN_PROGRESS | Implementation or testing is underway. |
| IMPLEMENTED | Implementation is complete but verification is pending. |
| VERIFIED | Implementation and required verification have passed. |
| BLOCKED | Progress is blocked by an unresolved dependency or issue. |
| DEFERRED | Explicitly postponed and not part of the current release. |

All requirements start with `NOT_STARTED`.

A requirement must not be marked `VERIFIED` without actual test evidence.

---

## 3. Instructor Requirement Traceability

| Source | Requirement | SRS Reference | Planned Component | Verification | Status |
|---|---|---|---|---|---|
| Assignment | Student event discovery | FR-DISC-01 | Event selectors and views | TC-DISC-01 | NOT_STARTED |
| Assignment | Event search by title | FR-DISC-02 | Event selectors | TC-DISC-02 | NOT_STARTED |
| Assignment | Category filtering | FR-DISC-03 | Event selectors | TC-DISC-03 | NOT_STARTED |
| Assignment | Display remaining capacity | FR-DISC-04 | Event selectors and templates | TC-DISC-04 | NOT_STARTED |
| Assignment | Event details | FR-DISC-05 | Event detail view and selector | TC-DISC-05 | NOT_STARTED |
| Assignment | Student registration | FR-REG-01, FR-REG-02 | Registration service | TC-REG-01 | NOT_STARTED |
| Assignment | Student cancellation | FR-REG-05 | Registration service | TC-REG-04 | NOT_STARTED |
| Assignment | Registration status | FR-REG-06 | Registration selector and views | TC-REG-06 | NOT_STARTED |
| Assignment | Waiting-list position | FR-REG-07 | Waiting-list selector | TC-WL-04 | NOT_STARTED |
| Assignment | Organizer creates events | FR-EVT-01 | Event service and forms | TC-EVT-01 | NOT_STARTED |
| Assignment | Organizer edits own events | FR-EVT-03 | Event service and permissions | TC-EVT-03 | NOT_STARTED |
| Assignment | Organizer cancels own events | FR-EVT-04 | Event service and permissions | TC-EVT-05 | NOT_STARTED |
| Assignment | Organizer sees participant count | FR-MY-05 | Event selectors | TC-PART-03 | NOT_STARTED |
| Assignment | Organizer sees confirmed participants | FR-PART-01 | Participant selector and views | TC-PART-01 | NOT_STARTED |
| Assignment | Organizer sees ordered waiting list | FR-PART-02 | Waiting-list selector and views | TC-PART-02 | NOT_STARTED |
| Assignment | Administrator manages users | FR-ADMIN-02 | Admin services and admin interface | TC-ADMIN-02 | NOT_STARTED |
| Assignment | Administrator grants Organizer role | FR-ADMIN-03 | User management service | TC-ADMIN-03 | NOT_STARTED |
| Assignment | Authentication | FR-AUTH-01 to FR-AUTH-03 | Django authentication | TC-AUTH-01 to TC-AUTH-03 | NOT_STARTED |
| Assignment | Exactly one role per user | FR-AUTH-04 | User model and database constraints | TC-AUTH-04 | NOT_STARTED |
| Assignment | Role-based access control | FR-AUTH-05 | Authorization layer | TC-AUTH-05 | NOT_STARTED |
| Assignment | MVC / layered architecture | Architecture requirements | Application structure | Architecture review | NOT_STARTED |
| Assignment | Service Layer for business rules | Architecture requirements | Services package | Architecture review | NOT_STARTED |
| Assignment | Automated tests for R1–R7 | All business rules | pytest suite | TC-R1 to TC-R7 | NOT_STARTED |
| Assignment | Authentication and role tests | FR-AUTH-01 to FR-AUTH-05 | Authentication and permission tests | TC-AUTH suite | NOT_STARTED |
| Assignment | Organizer ownership restrictions | FR-EVT-03, FR-EVT-04 | Event service and permissions | TC-EVT-04, TC-EVT-06 | NOT_STARTED |
| Assignment | Duplicate registration prevention | BR-04 | Registration service and DB constraint | TC-R4 | NOT_STARTED |
| Assignment | Concurrent registration safety | BR-01 | Registration service and PostgreSQL | TC-CON-01 | NOT_STARTED |
| Assignment | Automatic promotion | BR-03 | Registration service | TC-R3 | NOT_STARTED |
| Assignment | GitHub Actions | CI requirements | `.github/workflows/` | TC-CI-01 | NOT_STARTED |
| Assignment | README documentation | Documentation requirements | `README.md` | Documentation review | NOT_STARTED |
| Assignment | AI coding instructions | Documentation requirements | `AGENTS.md` | Documentation review | NOT_STARTED |
| Assignment | AI prompt evidence | Documentation requirements | `PROMPTS.md` | Documentation review | NOT_STARTED |
| Assignment | Deployment | Deployment requirements | Deployment configuration | TC-DEP-01 | NOT_STARTED |
| Assignment | Sample data and test accounts | Deployment requirements | Seed data and documentation | TC-DEP-02 | NOT_STARTED |
| Assignment | Secure environment configuration | Security requirements | Settings and deployment configuration | TC-DEP-03 | NOT_STARTED |

---

## 4. Business Rule Traceability

Every mandatory business rule must have a dedicated implementation target and automated verification.

| Rule | Business Requirement | Service Operation | Planned Test Module | Test ID | Status |
|---|---|---|---|---|---|
| R1 | Confirmed registrations never exceed capacity | `register_student()` | `test_registration.py` | TC-R1 | NOT_STARTED |
| R2 | Full events add new registrations to the end of the waiting list | `register_student()` | `test_waitlist.py` | TC-R2 | NOT_STARTED |
| R3 | Cancellation promotes the first eligible waiting participant | `cancel_registration()` | `test_promotion.py` | TC-R3 | NOT_STARTED |
| R4 | No duplicate active registrations | `register_student()` | `test_registration.py` | TC-R4 | NOT_STARTED |
| R5 | Registration and cancellation are forbidden after event start | Registration and cancellation services | `test_event_time_rules.py` | TC-R5 | NOT_STARTED |
| R6 | Capacity cannot be reduced below confirmed count | `update_event()` | `test_event_capacity.py` | TC-R6 | NOT_STARTED |
| R7 | Cancelled events are hidden publicly but retained in student history | `cancel_event()` | `test_event_cancellation.py` | TC-R7 | NOT_STARTED |

The operation names above are proposed application-service interfaces, not existing implemented functions.

---

## 5. Acceptance Criteria to Test Traceability

| Acceptance Criterion | Verification Test | Planned Test Module | Status |
|---|---|---|---|
| AC-AUTH-01 | TC-AUTH-01 | `test_authentication.py` | NOT_STARTED |
| AC-AUTH-02 | TC-AUTH-02 | `test_authentication.py` | NOT_STARTED |
| AC-AUTH-03 | TC-AUTH-03 | `test_authentication.py` | NOT_STARTED |
| AC-AUTH-04 | TC-AUTH-04 | `test_user_model.py` | NOT_STARTED |
| AC-AUTH-05 | TC-AUTH-05 | `test_permissions.py` | NOT_STARTED |
| AC-EVT-01 | TC-EVT-01 | `test_events.py` | NOT_STARTED |
| AC-EVT-02 | TC-EVT-02 | `test_event_validation.py` | NOT_STARTED |
| AC-EVT-03 | TC-EVT-03 | `test_events.py` | NOT_STARTED |
| AC-EVT-04 | TC-EVT-04 | `test_event_permissions.py` | NOT_STARTED |
| AC-EVT-05 | TC-EVT-05 | `test_event_cancellation.py` | NOT_STARTED |
| AC-EVT-06 | TC-EVT-06 | `test_event_permissions.py` | NOT_STARTED |
| AC-DISC-01 to AC-DISC-05 | TC-DISC-01 to TC-DISC-05 | `test_event_discovery.py` | NOT_STARTED |
| AC-REG-01 to AC-REG-07 | TC-REG-01 to TC-REG-07 | `test_registration.py` | NOT_STARTED |
| AC-WL-01 to AC-WL-04 | TC-WL-01 to TC-WL-04 | `test_waitlist.py` | NOT_STARTED |
| AC-TIME-01 to AC-TIME-03 | TC-TIME-01 to TC-TIME-03 | `test_event_time_rules.py` | NOT_STARTED |
| AC-CAP-01 to AC-CAP-04 | TC-CAP-01 to TC-CAP-04 | `test_event_capacity.py` | NOT_STARTED |
| AC-CANCEL-01 to AC-CANCEL-04 | TC-CANCEL-01 to TC-CANCEL-04 | `test_event_cancellation.py` | NOT_STARTED |
| AC-PART-01 to AC-PART-03 | TC-PART-01 to TC-PART-03 | `test_participants.py` | NOT_STARTED |
| AC-ADMIN-01 to AC-ADMIN-03 | TC-ADMIN-01 to TC-ADMIN-03 | `test_admin.py` | NOT_STARTED |
| AC-CON-01 to AC-CON-04 | TC-CON-01 to TC-CON-04 | `test_concurrency.py` | NOT_STARTED |
| AC-I18N-01 to AC-I18N-02 | TC-I18N-01 to TC-I18N-02 | `test_i18n.py` and UI tests | NOT_STARTED |
| AC-UI-01 to AC-UI-02 | TC-UI-01 to TC-UI-02 | Browser and responsive tests | NOT_STARTED |
| AC-CI-01 | TC-CI-01 | GitHub Actions workflow | NOT_STARTED |
| AC-DEP-01 to AC-DEP-03 | TC-DEP-01 to TC-DEP-03 | Deployment verification | NOT_STARTED |

---

## 6. Architecture Traceability

| Architecture Component | Responsibilities | Related Requirements | Planned Location |
|---|---|---|---|
| User Model | Identity, role, account data | FR-AUTH-01 to FR-AUTH-05 | `accounts/models.py` |
| Event Model | Event information, capacity, ownership, cancellation state | FR-EVT-01 to FR-EVT-06 | `events/models.py` |
| Registration Model | Student-event relationship and registration state | FR-REG-01 to FR-REG-07 | `registrations/models.py` |
| Authentication | Signup, login, logout | FR-AUTH-01 to FR-AUTH-03 | `accounts/` |
| Authorization | Role and ownership enforcement | FR-AUTH-05, FR-EVT-03, FR-EVT-04 | `accounts/permissions.py` and service checks |
| Event Services | Event creation, editing, cancellation | FR-EVT-01 to FR-EVT-06 | `events/services.py` |
| Registration Services | Registration and cancellation workflows | BR-01 to BR-05 | `registrations/services.py` |
| Waiting-List Services | Ordering and promotion | BR-02, BR-03 | `registrations/services.py` |
| Event Selectors | Event listing, filtering, and details | FR-DISC-01 to FR-DISC-05 | `events/selectors.py` |
| Registration Selectors | Personal history and registration status | FR-MY-01 to FR-MY-05 | `registrations/selectors.py` |
| Participant Selectors | Confirmed participants and waiting list | FR-PART-01 to FR-PART-03 | `registrations/selectors.py` |
| Forms | User input validation | FR-EVT-05 and related input requirements | `forms.py` in relevant apps |
| Views | HTTP request handling and responses | All presentation-facing requirements | `views.py` in relevant apps |
| Templates | User interface and presentation | UI and discovery requirements | `templates/` |
| Database Constraints | Uniqueness and integrity | BR-01, BR-04, BR-06 | Model constraints and migrations |
| GitHub Actions | Automated CI execution | AC-CI-01 | `.github/workflows/` |

The listed locations define the intended structure and may be refined during architecture implementation without changing requirement traceability.

---

## 7. Cross-Cutting Verification Requirements

The following checks apply across multiple features.

| Verification Area | Required Evidence | Status |
|---|---|---|
| Server-side authorization | Tests for all protected operations | NOT_STARTED |
| Database integrity | Constraint and migration tests | NOT_STARTED |
| Transaction safety | PostgreSQL transaction tests | NOT_STARTED |
| Concurrency | Concurrent registration and update tests | NOT_STARTED |
| Error handling | Tests for rejected operations | NOT_STARTED |
| Timezone correctness | Time-boundary tests using timezone-aware datetimes | NOT_STARTED |
| Data history | Tests confirming historical records are preserved | NOT_STARTED |
| CI reproducibility | Successful GitHub Actions execution | NOT_STARTED |
| Deployment security | Secret and environment configuration review | NOT_STARTED |

---

## 8. Documentation Traceability

| Document | Purpose | Status |
|---|---|---|
| `README.md` | Project overview, setup, test accounts, and usage | CREATED |
| `AGENTS.md` | AI coding and engineering instructions | CREATED |
| `SRS.md` | Functional and non-functional requirements | CREATED |
| `BUSINESS_RULES.md` | Mandatory business logic | CREATED |
| `ACCEPTANCE_CRITERIA.md` | Verifiable acceptance conditions | CREATED |
| `TRACEABILITY_MATRIX.md` | Requirement-to-test traceability | CREATED |
| `ARCHITECTURE.md` | Detailed system architecture | PLANNED |
| `TESTING_STRATEGY.md` | Test levels, methods, and execution strategy | PLANNED |
| `SECURITY.md` | Security controls and threat considerations | PLANNED |
| `DEPLOYMENT.md` | Deployment and configuration instructions | PLANNED |
| `PROMPTS.md` | Chronological evidence of AI-assisted development | PLANNED |

Document creation status does not imply that the requirements described in those documents have been implemented or verified.

---

## 9. Traceability Maintenance Rules

The following rules govern updates to this matrix:

1. Every new requirement must receive a unique identifier.
2. Every mandatory requirement must map to an implementation component.
3. Every critical business rule must map to at least one automated test.
4. Tests must use stable identifiers and descriptive names.
5. Test results must be based on actual execution.
6. A requirement must not be marked VERIFIED merely because its code exists.
7. Failed or skipped tests must not be reported as successful verification.
8. Any requirement change must be reflected in the SRS and relevant acceptance criteria.
9. Implementation paths may change, but requirement identifiers should remain stable.
10. Deferred requirements must have an explicit reason and approval.

---

## 10. Project Completion Gate

Before final submission, the project must satisfy all of the following:

- [ ] Every mandatory instructor requirement is mapped.
- [ ] Every mandatory feature is implemented.
- [ ] R1 through R7 have automated tests.
- [ ] Role-based access and organizer ownership are verified.
- [ ] PostgreSQL concurrency tests pass.
- [ ] GitHub Actions runs successfully.
- [ ] Deployment is accessible to the instructor.
- [ ] Sample data and test accounts are available.
- [ ] Required documentation is complete.
- [ ] AI-assisted development evidence is maintained.
- [ ] All critical acceptance criteria are verified.
- [ ] No unresolved critical defect violates the assignment requirements.

---

**End of Document**