# Requirements Traceability Matrix (RTM)

## Campus Events â€“ University Event Management and Registration Platform

**Repository:** [VimWay-ir/campus-events](https://github.com/VimWay-ir/campus-events)

**Production Application:** https://campus-events-352i.onrender.com

**Latest Verified Code Commit:** `7f862694de31723379a6ed026098ce73d980215d`

**Latest Recorded Full Test Suite:** 60 tests passed

---

## 1. Purpose

This document establishes traceability between the project requirements, implemented features, business rules, automated tests, and verification activities.

Its purpose is to:

- Demonstrate how the instructor's requirements are addressed.
- Connect business rules R1â€“R7 to their implementation and automated tests.
- Identify the test modules responsible for verifying each feature.
- Record the current implementation and verification status.
- Distinguish automated test evidence from manual production verification.
- Identify remaining submission and verification activities.

The matrix reflects the latest reviewed project state. It does not claim that every possible scenario, security vulnerability, or concurrency condition has been exhaustively tested.

## 2. Status Definitions

| Status | Meaning |
|---|---|
| IMPLEMENTED | The feature or requirement has been implemented in the codebase. |
| VERIFIED | Supporting automated tests or documented manual verification have passed. |
| PARTIALLY VERIFIED | The feature exists, but verification is limited to specific scenarios or environments. |
| PENDING | The activity has not yet been completed or its completion has not been confirmed. |

A feature may be implemented while its complete production behavior remains only partially verified.

---

## 3. Functional Requirements Traceability

| ID | Requirement | Implementation / Evidence | Status |
|---|---|---|---|
| FR-01 | Students can view upcoming active events. | Event listing, selectors, and event list view tests. | VERIFIED |
| FR-02 | Students can search events by title. | Event selectors and search-related tests. | VERIFIED |
| FR-03 | Students can filter events by category. | Event selectors and category filter tests. | VERIFIED |
| FR-04 | Students can view event details. | Event detail view and access tests. | VERIFIED |
| FR-05 | Students can view event capacity information. | Event list capacity display and view tests. | VERIFIED |
| FR-06 | Students can register for events. | Registration service and view workflows. | VERIFIED |
| FR-07 | Students can cancel their registrations. | Registration cancellation service and related tests. | VERIFIED |
| FR-08 | Students can view their registration history. | My Registrations view and historical registration tests. | VERIFIED |
| FR-09 | Students can see their waiting-list position. | Registration selector, template, and position update tests. | VERIFIED |
| FR-10 | Organizers can create and manage their own events. | Organizer event management views and ownership restrictions. | VERIFIED |
| FR-11 | Organizers can edit their own events. | Event update service and organizer authorization tests. | VERIFIED |
| FR-12 | Organizers can cancel their own events. | Event cancellation service and view tests. | VERIFIED |
| FR-13 | Organizers can inspect confirmed registrations and waiting-list participants. | Organizer event management and registration-related functionality. | VERIFIED |
| FR-14 | Organizers cannot manage another organizer's events. | Ownership and authorization tests. | VERIFIED |
| FR-15 | Administrators can access administrative functionality. | Role-based access controls and Django Admin configuration. | VERIFIED |
| FR-16 | Administrators can manage users and assign organizer roles. | Django Admin and administrator permissions. | IMPLEMENTED |
| FR-17 | Users are redirected to the appropriate dashboard after login. | Role-specific login redirect implementation and tests. | VERIFIED |
| FR-18 | Users can log out securely through POST requests. | Logout view and authentication tests. | VERIFIED |

---

## 4. Business Rules Traceability (R1â€“R7)

The business rules are implemented in the service layer. Views are responsible for handling requests and responses, while selectors provide query-oriented access to application data.

| Rule | Business Requirement | Implementation Evidence | Automated Test Evidence | Status |
|---|---|---|---|---|
| R1 | Confirmed registrations must never exceed event capacity. | Registration service and capacity validation. | `test_confirmed_registrations_never_exceed_event_capacity`; `test_concurrent_registrations_never_exceed_capacity` | VERIFIED |
| R2 | A student must enter the waiting list when an event has no available capacity. | Registration service and waiting-list status handling. | `test_registration_is_waitlisted_when_event_is_full`; `test_new_waitlisted_students_are_added_to_queue_in_order` | VERIFIED |
| R3 | When a confirmed place becomes available, the first eligible waiting-list participant must be promoted according to FIFO order. | Registration cancellation and event capacity update services. | `test_first_waitlisted_student_is_promoted_after_cancellation`; `test_waitlist_promotion_follows_fifo_order`; `test_update_event_saves_changes_and_promotes_waitlisted_students_in_fifo_order`; `test_increasing_capacity_promotes_waitlisted_student` | VERIFIED |
| R4 | A student cannot have duplicate active registrations for the same event. | Registration service validation. | `test_duplicate_active_registration_is_rejected` | VERIFIED |
| R5 | Registration and cancellation must be rejected after an event has started. | Registration service time validation. | `test_registration_is_rejected_after_event_starts`; `test_cancellation_is_rejected_after_event_starts` | VERIFIED |
| R6 | An organizer cannot reduce event capacity below the number of confirmed registrations. | Event update service validation and organizer view handling. | `test_update_event_rejects_capacity_below_confirmed_count`; `test_update_event_keeps_capacity_when_equal_to_confirmed_count`; `test_organizer_cannot_reduce_capacity_below_confirmed_count` | VERIFIED |
| R7 | A cancelled event must remain visible in students' registration history. | Event cancellation and historical registration handling. | `test_cancel_event_preserves_registration_history`; `test_cancelled_event_remains_visible_in_student_registrations` | VERIFIED |

### 4.1 Additional Business Rule Verification

The following tests support related business behavior:

- `test_cancel_event_cancels_active_registrations`
- `test_student_can_register_again_after_cancellation`
- `test_registration_is_confirmed_when_capacity_is_available`
- `test_registration_is_waitlisted_when_event_is_full`
- `test_waitlist_position_is_displayed_and_updated`

These tests verify registration state transitions, cancellation behavior, waiting-list ordering, and the visibility of the current waiting-list position.

---

## 5. Role-Based Access Control Traceability

| ID | Access Requirement | Verification Evidence | Status |
|---|---|---|---|
| RBAC-01 | Students can access student functionality. | Student dashboard and allowed-role tests. | VERIFIED |
| RBAC-02 | Organizers can access organizer functionality. | Organizer dashboard and allowed-role tests. | VERIFIED |
| RBAC-03 | Administrators can access administrator functionality. | Administrator dashboard and Django Admin access tests. | VERIFIED |
| RBAC-04 | Students cannot access organizer-only functionality. | Unauthorized role and student access tests. | VERIFIED |
| RBAC-05 | Organizers cannot access Django Admin without administrator privileges. | Admin privilege and decorator tests. | VERIFIED |
| RBAC-06 | Superuser status must not bypass application role restrictions. | Superuser role restriction tests. | VERIFIED |
| RBAC-07 | Anonymous users must be redirected to login when authentication is required. | Authentication and decorator tests. | VERIFIED |
| RBAC-08 | An administrator accessing Django Admin must have the required superuser privileges. | Administrator permission tests. | VERIFIED |

### 5.1 Production Access Verification

The following role restrictions were manually checked in the deployed application:

- Student attempting to access the organizer dashboard: denied.
- Student attempting to access Django Admin: denied.
- Organizer attempting to access Django Admin: denied.
- Administrator accessing Django Admin: allowed.

These checks demonstrate the tested access-control scenarios. They do not constitute a complete penetration test.

---

## 6. Automated Test Traceability

The project contains nine test modules across the three main Django applications.

### 6.1 Accounts Tests

**File:** `accounts/test_views.py`

| Test | Purpose |
|---|---|
| `test_student_sees_student_dashboard` | Verifies the student dashboard. |
| `test_organizer_sees_organizer_dashboard` | Verifies the organizer dashboard. |
| `test_admin_sees_admin_dashboard` | Verifies the administrator dashboard. |
| `test_superuser_with_student_role_sees_student_dashboard` | Verifies dashboard selection based on application role. |
| `test_create_superuser_assigns_admin_role` | Verifies administrator role assignment during superuser creation. |
| `test_anonymous_user_is_redirected_to_login` | Verifies authentication redirection. |
| `test_logout_requires_post` | Verifies that logout requires POST. |
| `test_user_can_logout_with_post` | Verifies successful logout. |
| `test_authenticated_user_is_redirected_from_login` | Verifies login redirection for authenticated users. |
| `test_login_redirects_all_roles_to_their_dashboard` | Verifies role-specific login redirects. |

**File:** `accounts/tests/test_decorators.py`

| Test | Purpose |
|---|---|
| `test_allowed_role_can_access_view` | Verifies access for an authorized role. |
| `test_unauthorized_role_is_denied` | Verifies denial for an unauthorized role. |
| `test_admin_without_superuser_privileges_is_denied` | Verifies administrator privilege restrictions. |
| `test_superuser_cannot_bypass_organizer_restrictions` | Verifies organizer restrictions for superusers. |
| `test_superuser_with_student_role_is_denied` | Verifies application role restrictions for superusers. |
| `test_admin_superuser_can_access_admin_view` | Verifies administrator access to protected admin functionality. |
| `test_unauthenticated_user_is_redirected` | Verifies authentication redirection. |

### 6.2 Events Tests

**File:** `events/tests/test_query_performance.py`

| Test | Purpose |
|---|---|
| `test_measure_event_list_queries` | Measures event-list database query behavior. |
| `test_waitlist_position_is_calculated_correctly` | Verifies waiting-list position calculation. |
| `test_unregistered_student_has_no_registration_or_waitlist_position` | Verifies the absence of registration and waiting-list position for an unregistered student. |

**File:** `events/tests/test_selectors.py`

| Test | Purpose |
|---|---|
| `test_returns_only_active_upcoming_events` | Verifies active upcoming event selection. |
| `test_excludes_past_events` | Verifies exclusion of past events. |
| `test_excludes_cancelled_events` | Verifies exclusion of cancelled events from public event selection. |
| `test_searches_events_by_title` | Verifies title-based event search. |
| `test_filters_events_by_category` | Verifies category filtering. |

**File:** `events/tests/test_services.py`

| Test | Purpose |
|---|---|
| `test_cancel_event_cancels_active_registrations` | Verifies registration handling after event cancellation. |
| `test_cancel_event_preserves_registration_history` | Verifies preservation of registration history. |
| `test_update_event_rejects_capacity_below_confirmed_count` | Verifies R6 capacity validation. |
| `test_update_event_saves_changes_and_promotes_waitlisted_students_in_fifo_order` | Verifies event updates and FIFO promotion. |
| `test_update_event_keeps_capacity_when_equal_to_confirmed_count` | Verifies valid capacity updates at the confirmed registration boundary. |

**File:** `events/tests/test_views.py`

| Test | Purpose |
|---|---|
| `test_event_list_requires_login` | Verifies event-list authentication requirements. |
| `test_student_can_view_public_events` | Verifies student access to public events. |
| `test_event_list_shows_capacity_for_student` | Verifies capacity information for students. |
| `test_event_list_shows_capacity_for_organizer` | Verifies capacity information for organizers. |
| `test_superuser_with_student_role_can_view_public_events` | Verifies role-based public event access. |
| `test_superuser_cannot_access_organizer_event_management` | Verifies organizer access restrictions. |
| `test_student_can_view_event_detail` | Verifies student event-detail access. |
| `test_organizer_can_view_event_detail` | Verifies organizer event-detail access. |
| `test_superuser_can_view_event_detail` | Verifies event-detail access for a superuser. |
| `test_cancelled_event_is_not_shown_in_public_list` | Verifies exclusion of cancelled events from the public list. |
| `test_student_cannot_access_organizer_event_management` | Verifies student restrictions. |
| `test_organizer_cannot_edit_another_organizers_event` | Verifies event ownership restrictions for editing. |
| `test_organizer_cannot_cancel_another_organizers_event` | Verifies event ownership restrictions for cancellation. |
| `test_event_cancellation_requires_post` | Verifies POST-only event cancellation. |
| `test_organizer_cannot_reduce_capacity_below_confirmed_count` | Verifies R6 at the view level. |
| `test_increasing_capacity_promotes_waitlisted_student` | Verifies promotion after increasing event capacity. |
| `test_organizer_can_cancel_own_event` | Verifies organizer event cancellation. |

### 6.3 Registrations Tests

**File:** `registrations/tests/test_concurrency.py`

| Test | Purpose |
|---|---|
| `test_concurrent_registrations_never_exceed_capacity` | Verifies that concurrent registration attempts do not cause confirmed registrations to exceed event capacity. |

**File:** `registrations/tests/test_services.py`

| Test | Purpose |
|---|---|
| `test_registration_is_confirmed_when_capacity_is_available` | Verifies confirmation when capacity is available. |
| `test_registration_is_waitlisted_when_event_is_full` | Verifies waiting-list entry when capacity is full. |
| `test_duplicate_active_registration_is_rejected` | Verifies duplicate registration prevention. |
| `test_first_waitlisted_student_is_promoted_after_cancellation` | Verifies promotion after cancellation. |
| `test_registration_is_rejected_after_event_starts` | Verifies registration time restrictions. |
| `test_cancellation_is_rejected_after_event_starts` | Verifies cancellation time restrictions. |
| `test_student_can_register_again_after_cancellation` | Verifies re-registration after cancellation. |
| `test_waitlist_promotion_follows_fifo_order` | Verifies FIFO promotion order. |
| `test_new_waitlisted_students_are_added_to_queue_in_order` | Verifies waiting-list insertion order. |
| `test_confirmed_registrations_never_exceed_event_capacity` | Verifies capacity enforcement. |

**File:** `registrations/tests/test_views.py`

| Test | Purpose |
|---|---|
| `test_cancelled_event_remains_visible_in_student_registrations` | Verifies R7 in the student registration history. |
| `test_waitlist_position_is_displayed_and_updated` | Verifies that waiting-list position is displayed and updated after queue changes. |

### 6.4 Test Count Summary

| Application | Test Module | Number of Tests |
|---|---|---:|
| Accounts | `accounts/test_views.py` | 10 |
| Accounts | `accounts/tests/test_decorators.py` | 7 |
| Events | `events/tests/test_query_performance.py` | 3 |
| Events | `events/tests/test_selectors.py` | 5 |
| Events | `events/tests/test_services.py` | 5 |
| Events | `events/tests/test_views.py` | 17 |
| Registrations | `registrations/tests/test_concurrency.py` | 1 |
| Registrations | `registrations/tests/test_services.py` | 10 |
| Registrations | `registrations/tests/test_views.py` | 2 |
| **Total** | **9 test modules** | **60** |

**Latest recorded full-suite result:** 60 tests passed.

The full test suite was executed inside the Docker web container using:

```bash
docker exec campus_events_web python manage.py test
```

The recorded result confirms that all 60 tests passed in the tested environment. It does not establish that every possible input, deployment configuration, or concurrency interleaving has been covered.

---

## 7. Architecture and Quality Requirements

| ID | Requirement | Evidence | Status |
|---|---|---|---|
| ARCH-01 | Business rules should be implemented in the service layer. | Event and registration service modules and related tests. | VERIFIED |
| ARCH-02 | Database queries should be separated into selectors where appropriate. | Event and registration selector modules. | IMPLEMENTED |
| ARCH-03 | Views should not contain core business logic. | Service and selector usage across application views. | IMPLEMENTED |
| ARCH-04 | Database operations involving critical registration changes should use transaction-aware handling. | Registration services and concurrency test. | VERIFIED |
| ARCH-05 | Waiting-list ordering must be deterministic. | FIFO ordering and tie-breaking behavior in queue-related implementation. | VERIFIED |
| ARCH-06 | Organizers must only manage their own events. | Ownership checks and event view tests. | VERIFIED |
| ARCH-07 | The application should provide understandable role-specific interfaces. | Student, organizer, and administrator dashboards. | IMPLEMENTED |
| PERF-01 | Event-list database queries should be optimized. | `events/tests/test_query_performance.py`. | VERIFIED |
| PERF-02 | Waiting-list position should be calculated without unnecessary per-record queries. | Selector implementation and query-related tests. | VERIFIED |

### 7.1 Query Performance Verification

The event-list query optimization was evaluated using the query performance test.

For the tested scenario involving 10 events, the recorded query count was reduced from 53 to 4.

This result applies to that tested scenario and should not be interpreted as a universal query count for all event-list sizes, database states, or application configurations.

---

## 8. Security and Authentication Requirements

| ID | Requirement | Evidence | Status |
|---|---|---|---|
| SEC-01 | Secret values must not be hardcoded in production configuration. | Environment-based configuration and `.env` handling. | VERIFIED |
| SEC-02 | Debug mode must be disabled in production. | Production configuration review. | VERIFIED |
| SEC-03 | CSRF protection must be enabled. | Django CSRF middleware and application configuration. | VERIFIED |
| SEC-04 | Production requests must use HTTPS-related security configuration. | Secure cookie, HTTPS, and HSTS configuration review. | VERIFIED |
| SEC-05 | Environment files must not be committed to Git. | `.gitignore` and Git tracking/ignore checks. | VERIFIED |
| SEC-06 | Database backup files must not be committed to Git. | `.gitignore` and Git tracking/ignore checks. | VERIFIED |
| SEC-07 | Login attempts should be rate-limited. | Django Axes integration and local verification. | PARTIALLY VERIFIED |
| SEC-08 | Role restrictions must be enforced server-side. | Authentication decorators and role-based tests. | VERIFIED |
| SEC-09 | Logout must require POST. | Logout implementation and automated tests. | VERIFIED |

### 8.1 Login Rate Limiting

Django Axes was integrated to provide login-attempt protection.

The configuration and local behavior were tested. However, the production lockout behavior has not been independently verified through a dedicated production lockout test.

Therefore, the production behavior of this control is recorded as partially verified.

### 8.2 Production Database Backup and Restore

A production database backup and restore verification was performed.

The recorded procedure included:

1. Creating a production PostgreSQL backup.
2. Transferring the backup to the local environment.
3. Inspecting the backup using `pg_restore --list`.
4. Restoring it into a separate test database.
5. Checking the restored tables and record counts.
6. Removing the temporary test database after verification.

The backup files were kept outside Git tracking and ignored by `.gitignore`.

This activity verifies the tested backup and restore procedure; it does not establish a recurring automated backup schedule or a formally tested disaster recovery plan.

---

## 9. Deployment and Production Verification

### 9.1 Deployment Status

| ID | Requirement | Evidence | Status |
|---|---|---|---|
| DEP-01 | Application must be deployed and publicly accessible. | https://campus-events-352i.onrender.com | VERIFIED |
| DEP-02 | Application must use PostgreSQL in production. | Production database configuration and backup/restore verification. | VERIFIED |
| DEP-03 | Production configuration must use environment variables. | Production environment configuration review. | VERIFIED |
| DEP-04 | Static files must be configured for production serving. | Whitenoise and deployment configuration. | IMPLEMENTED |
| DEP-05 | Application must support production execution through Gunicorn. | Production deployment configuration. | IMPLEMENTED |
| DEP-06 | Database migrations must be applied in the production environment. | Production application operation and deployment verification. | VERIFIED |
| DEP-07 | Sample accounts must be available for demonstration. | Four active production accounts were verified. | VERIFIED |
| DEP-08 | Production behavior must be checked through representative workflows. | Manual production smoke test. | VERIFIED |

### 9.2 Production Smoke Test

The following workflow was manually verified in the deployed application:

1. An organizer created an event with a capacity of one.
2. The first student registered and received confirmed status.
3. The second student registered and entered the waiting list.
4. The waiting-list position was displayed.
5. The organizer inspected the participants and waiting-list information.
6. The first student cancelled the confirmed registration.
7. The second student was automatically promoted.
8. The organizer cancelled the event.
9. Both students could still see the cancelled event in their registration history.
10. The organizer could see the cancelled event.

This verifies the tested end-to-end workflow in the deployed application.

It does not replace automated production monitoring or exhaustive acceptance testing.

### 9.3 Verified Production Demo Accounts

The following accounts were verified as active in the production application:

| Username | Application Role | Verification |
|---|---|---|
| `Admin_Willie` | Administrator | Active |
| `milad_uok` | Organizer | Active |
| `test_student_01` | Student | Active |
| `test_student_02` | Student | Active |

Passwords are intentionally excluded from this document.

Demo accounts should remain available for instructor evaluation unless there is a specific security or administrative reason to change them.

---

## 10. User Interface and Accessibility Verification

| ID | Requirement | Evidence | Status |
|---|---|---|---|
| UI-01 | The application should provide role-specific dashboards. | Accounts dashboard tests and production verification. | VERIFIED |
| UI-02 | Event information should be presented clearly. | Event list and detail views. | IMPLEMENTED |
| UI-03 | Students should be able to identify registration and waiting-list status. | Registration history and waiting-list position display. | VERIFIED |
| UI-04 | The interface should support common mobile viewport sizes. | Event listing reviewed at 390 أ— 844 viewport size. | PARTIALLY VERIFIED |
| UI-05 | All application pages should be checked for mobile layout issues. | A complete multi-page mobile audit has not been confirmed. | PENDING |

The mobile review confirmed that the event listing did not exhibit horizontal overflow at the tested viewport size of 390 أ— 844.

This review was limited to the event listing page. It must not be interpreted as a complete responsive-design or accessibility audit of the entire application.

---

## 11. Documentation and AI-Assisted Development Traceability

| Document | Purpose | Status |
|---|---|---|
| `README.md` | Project overview, setup, execution, testing, deployment, and demonstration information. | IMPLEMENTED |
| `AGENTS.md` | Project-specific development instructions and architectural constraints for AI coding agents. | IMPLEMENTED |
| `PROMPTS.md` | Chronological record of AI-assisted development prompts and outcomes. | IMPLEMENTED |
| `SRS.md` | Software requirements specification. | PRESENT |
| `ACCEPTANCE_CRITERIA.md` | Acceptance criteria for application functionality. | PRESENT |
| `BUSINESS_RULES.md` | Formal description of business rules R1â€“R7. | PRESENT |
| `ARCHITECTURE.md` | Application architecture and design documentation. | PRESENT |
| `TESTING_STRATEGY.md` | Testing approach and verification strategy. | PRESENT |
| `SECURITY.md` | Security requirements and configuration documentation. | PRESENT |
| `DEPLOYMENT.md` | Deployment configuration and operational instructions. | PRESENT |
| `TRACEABILITY_MATRIX.md` | Mapping of requirements to implementation and verification evidence. | IMPLEMENTED |

The presence of a document does not, by itself, prove that every statement in it is current. The supporting documentation should remain consistent with the implemented code and the latest verified project state.

### 11.1 AI-Assisted Development Evidence

`PROMPTS.md` records the development process, including:

- Assignment analysis and requirements extraction.
- Software requirements and business rule formalization.
- Architecture and testing strategy.
- Security and deployment planning.
- Django application implementation.
- Registration services and business rules.
- Authentication and authorization.
- Docker and continuous integration.
- Query optimization.
- Login rate limiting.
- Production configuration and database backup verification.
- Waiting-list position implementation and concurrency-test improvements.

The prompt history documents AI assistance and development decisions. It should not be interpreted as evidence that AI-generated code is automatically correct or fully verified.

---

## 12. Continuous Integration

| ID | Requirement | Evidence | Status |
|---|---|---|---|
| CI-01 | Automated tests should run through GitHub Actions. | GitHub Actions workflow in the repository. | IMPLEMENTED |
| CI-02 | Tests should run when changes are pushed. | Successful GitHub Actions run for commit `7f86269`. | VERIFIED |
| CI-03 | The latest recorded full test suite should pass. | 60 tests passed in Docker. | VERIFIED |

**Latest recorded successful commit:**

```text
7f862694de31723379a6ed026098ce73d980215d
```

**Latest recorded test command:**

```bash
docker exec campus_events_web python manage.py test
```

**Recorded result:**

```text
Ran 60 tests
OK
```

The successful CI result is associated with the commit identified above. This document does not claim that every subsequent local documentation change has already been pushed or tested by GitHub Actions.

---

## 13. Known Limitations and Remaining Submission Work

The following table distinguishes implemented application functionality from tasks that still require final administrative or verification work.

| Item | Current Situation | Remaining Action |
|---|---|---|
| Core application features | Implemented and tested. | No known core implementation task remains in this matrix. |
| Business rules R1â€“R7 | Implemented with automated test coverage. | Preserve tests during future changes. |
| Waiting-list position | Implemented and tested. | No known implementation task remains. |
| Concurrency handling | A concurrent registration test passes. | Do not interpret one concurrency test as proof against all possible race conditions. |
| Role-based access control | Automated and representative production checks passed. | Maintain server-side enforcement. |
| Login rate limiting | Locally verified; production lockout behavior not independently tested. | Consider a controlled production verification if appropriate. |
| Production deployment | Public application is available. | Confirm the exact deployed commit before final submission if required. |
| Mobile responsiveness | Event listing reviewed at 390 أ— 844. | Review the remaining important pages on mobile. |
| Full accessibility audit | Not established by the current evidence. | Perform additional accessibility checks if required. |
| Demo accounts | Four active accounts verified. | Include safe access instructions in the README without exposing production secrets. |
| Documentation | Project documentation files are present. | Review consistency across all documentation files. |
| Instructor repository access | Not confirmed by the evidence in this matrix. | Add the instructor as a GitHub collaborator using the correct GitHub account. |
| Final submission | Repository and production application are available. | Submit both links through the instructor's specified submission channel. |

---

## 14. Final Verification Checklist

### Application

- [x] Student functionality implemented.
- [x] Organizer functionality implemented.
- [x] Administrator functionality implemented.
- [x] Registration and cancellation workflows implemented.
- [x] Capacity management implemented.
- [x] FIFO waiting-list promotion implemented.
- [x] Waiting-list position displayed.
- [x] Cancelled event history preserved.
- [x] Role-based access restrictions implemented.

### Business Rules and Testing

- [x] R1â€“R7 implemented.
- [x] Automated tests cover the principal R1â€“R7 scenarios.
- [x] Automated test modules identified.
- [x] Full recorded test suite passed: 60 tests.
- [x] Concurrency test passed.
- [x] Query performance tests passed.

### Security and Operations

- [x] Environment-based configuration reviewed.
- [x] Production debug and security settings reviewed.
- [x] Sensitive environment and backup files ignored by Git.
- [x] Production database backup and restore procedure verified.
- [x] Role restrictions checked in Production.
- [ ] Production login lockout behavior independently verified.
- [ ] Complete mobile and accessibility audit performed.

### Deployment and Submission

- [x] Production application publicly accessible.
- [x] Representative production smoke test completed.
- [x] Four production demo accounts verified.
- [x] GitHub Actions successful for the recorded commit.
- [ ] Exact deployed commit confirmed, if required.
- [ ] Instructor GitHub collaborator access confirmed.
- [ ] Final repository and production URLs submitted through the required channel.

---

## 15. Final Project Verification Statement

At the latest recorded verification point, Campus Events had:

- Three primary Django applications: `accounts`, `events`, and `registrations`.
- Role-based functionality for students, organizers, and administrators.
- Service-layer implementation of the principal registration and event-management business rules.
- Automated test coverage across nine test modules.
- A recorded full-suite result of 60 passing tests.
- A successful GitHub Actions run for commit `7f862694de31723379a6ed026098ce73d980215d`.
- A publicly accessible production deployment.
- Successful manual verification of representative registration, waiting-list, cancellation, and role-restriction workflows.
- Documented AI-assisted development activities.

The remaining items are primarily final submission checks and limited additional verification activities identified in Section 13.

This traceability matrix records the evidence available at the time of its preparation. Any future code, configuration, or deployment changes should be followed by the appropriate tests and updates to this document.
