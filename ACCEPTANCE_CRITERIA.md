# Acceptance Criteria

## Campus Events

**Document Version:** 1.0  
**Status:** Baseline  
**Related Documents:** `SRS.md`, `BUSINESS_RULES.md`

---

## 1. Purpose

This document defines the conditions that must be satisfied for Campus Events to be considered functionally acceptable.

Each acceptance criterion must be verifiable through manual testing, automated testing, or both.

A feature must not be considered complete merely because its interface exists. Its expected behavior, authorization rules, data integrity, and error handling must also be verified.

## 2. Acceptance Principles

A requirement is accepted only when:

1. The expected behavior is implemented.
2. Valid operations produce the expected result.
3. Invalid operations are rejected safely.
4. Authorization is enforced on the server.
5. Relevant database changes remain consistent.
6. Automated tests cover critical behavior.
7. No existing mandatory requirement is broken.

## 3. Authentication and User Management

### AC-AUTH-01 — User Registration

**Given** a visitor who does not have an account,

**When** the visitor submits valid registration information,

**Then** the system creates a user account successfully.

**And** the new account receives the permitted default application role.

**And** invalid or duplicate account information is rejected.

**Verification:** Automated test.

### AC-AUTH-02 — User Login

**Given** an existing user with valid credentials,

**When** the user submits the login form,

**Then** the system authenticates the user and establishes an authenticated session.

**And** invalid credentials do not grant access.

**Verification:** Automated test.

### AC-AUTH-03 — User Logout

**Given** an authenticated user,

**When** the user logs out,

**Then** the authenticated session is terminated.

**And** protected pages and operations are no longer accessible without authentication.

**Verification:** Automated test.

### AC-AUTH-04 — Exactly One Application Role

**Given** a registered user,

**When** the user's application role is inspected or modified,

**Then** the user must have exactly one valid application role:

- STUDENT
- ORGANIZER
- ADMIN

**And** invalid role combinations must be rejected.

**Verification:** Automated test and database integrity test.

### AC-AUTH-05 — Role-Based Access

**Given** users with different application roles,

**When** each user attempts to access protected operations,

**Then** the system permits only operations authorized for that role.

**Verification:** Automated permission tests.

## 4. Event Management

### AC-EVT-01 — Create Event

**Given** an authenticated organizer,

**When** the organizer submits valid event information,

**Then** the system creates the event and associates it with that organizer.

**And** the event contains all mandatory fields.

**Verification:** Automated test.

### AC-EVT-02 — Invalid Event Data

**Given** an organizer submitting incomplete or invalid event information,

**When** the organizer attempts to create or update an event,

**Then** the system rejects the invalid data and provides understandable validation feedback.

**Verification:** Automated form and service tests.

### AC-EVT-03 — Edit Own Event

**Given** an organizer who owns an event,

**When** the organizer submits a valid update,

**Then** the system updates the event successfully, subject to all business rules.

**Verification:** Automated test.

### AC-EVT-04 — Prevent Unauthorized Event Editing

**Given** an organizer who does not own a particular event,

**When** that organizer attempts to modify the event,

**Then** the system rejects the operation.

**And** the original event data remains unchanged.

**Verification:** Automated authorization test.

### AC-EVT-05 — Cancel Own Event

**Given** an organizer who owns an active event,

**When** the organizer cancels the event,

**Then** the event becomes cancelled.

**And** the event is excluded from public discovery.

**And** its historical information remains available.

**Verification:** Automated test.

### AC-EVT-06 — Prevent Unauthorized Event Cancellation

**Given** an organizer who does not own an event,

**When** the organizer attempts to cancel it,

**Then** the operation is rejected and the event remains unchanged.

**Verification:** Automated authorization test.

## 5. Event Discovery

### AC-DISC-01 — Display Upcoming Events

**Given** a visitor or authenticated user,

**When** the user opens the public event listing,

**Then** the system displays eligible upcoming, non-cancelled events.

**And** past and cancelled events are excluded.

**Verification:** Automated query test.

### AC-DISC-02 — Search by Title

**Given** multiple published events,

**When** a user searches using a title keyword,

**Then** the system displays matching events according to the documented search behavior.

**And** unrelated events are excluded.

**Verification:** Automated test.

### AC-DISC-03 — Filter by Category

**Given** events belonging to different categories,

**When** a user selects a category,

**Then** only matching events are displayed.

**Verification:** Automated test.

### AC-DISC-04 — Display Remaining Capacity

**Given** an event with a known capacity and confirmed participant count,

**When** its information is displayed,

**Then** remaining capacity equals:

`capacity - confirmed_count`

**And** the displayed value is never negative.

**Verification:** Automated test.

### AC-DISC-05 — Event Details

**Given** an existing event,

**When** a user opens its detail page,

**Then** the system displays its relevant information, including title, description, category, schedule, venue, and capacity.

**And** an authenticated student can see their own registration state when applicable.

**Verification:** Automated test.

## 6. Student Registration

### AC-REG-01 — Confirm Registration

**Given** an eligible student and an active event with available capacity,

**When** the student submits a registration request,

**Then** the system creates a CONFIRMED registration.

**And** the confirmed participant count increases by exactly one.

**Verification:** Automated service and database test.

### AC-REG-02 — Register for a Full Event

**Given** an eligible student and an event with no remaining capacity,

**When** the student submits a registration request,

**Then** the system creates a WAITLISTED registration.

**And** the confirmed participant count remains unchanged.

**Verification:** Automated service test.

### AC-REG-03 — Prevent Duplicate Active Registration

**Given** a student who already has a CONFIRMED or WAITLISTED registration for an event,

**When** the student attempts to register again,

**Then** the system rejects the request.

**And** no additional active registration is created.

**Verification:** Automated service and database constraint test.

### AC-REG-04 — Cancel Confirmed Registration

**Given** a student with a CONFIRMED registration for an eligible event,

**When** the student cancels the registration,

**Then** the registration becomes CANCELLED.

**And** the released seat is handled according to R3.

**Verification:** Automated service test.

### AC-REG-05 — Cancel Waitlisted Registration

**Given** a student with a WAITLISTED registration,

**When** the student cancels the registration,

**Then** the registration becomes CANCELLED.

**And** the waiting-list position is recalculated for the remaining active entries.

**Verification:** Automated service test.

### AC-REG-06 — Display Registration Status

**Given** a student viewing an event,

**When** the student has an existing registration,

**Then** the system displays the correct current state:

- Confirmed
- Waitlisted
- Cancelled

**And** the system does not expose another student's private registration information.

**Verification:** Automated test.

### AC-REG-07 — Display Waiting-List Position

**Given** a student with a WAITLISTED registration,

**When** the student views their registration details,

**Then** the system displays their current position in the ordered waiting list.

**And** the position reflects the current authoritative waiting-list state.

**Verification:** Automated test.

## 7. Waiting-List Management

### AC-WL-01 — Preserve Registration Order

**Given** multiple students waiting for the same event,

**When** their waiting-list entries are retrieved,

**Then** they are returned in deterministic registration order.

**Verification:** Automated ordering test.

### AC-WL-02 — Automatic Promotion

**Given** an event with at least one CONFIRMED participant and one WAITLISTED participant,

**When** a confirmed participant successfully cancels,

**Then** the first eligible waiting-list participant becomes CONFIRMED.

**And** the waiting-list participant's previous status changes accordingly.

**And** the confirmed count remains within capacity.

**Verification:** Automated transaction test.

### AC-WL-03 — No Waiting-List Participant

**Given** an event with no waiting-list participants,

**When** a confirmed participant cancels,

**Then** the cancellation succeeds and one seat becomes available.

**Verification:** Automated test.

### AC-WL-04 — Waiting-List Cancellation

**Given** a student with a WAITLISTED registration,

**When** that student cancels,

**Then** no confirmed participant is displaced or promoted unnecessarily.

**And** the remaining waiting-list order is preserved.

**Verification:** Automated test.

## 8. Past Event Restrictions

### AC-TIME-01 — Registration Before Event Start

**Given** the current server time is before the event start datetime,

**When** an eligible student registers,

**Then** the request may proceed subject to all other business rules.

**Verification:** Automated test using controlled time.

### AC-TIME-02 — Registration at or After Event Start

**Given** the current server time is equal to or later than the event start datetime,

**When** a student attempts registration,

**Then** the system rejects the operation.

**Verification:** Automated test using controlled time.

### AC-TIME-03 — Cancellation at or After Event Start

**Given** an event that has already started,

**When** a student attempts to cancel a registration,

**Then** the system rejects the operation.

**And** the existing registration remains unchanged.

**Verification:** Automated test using controlled time.

## 9. Capacity Management

### AC-CAP-01 — Valid Capacity Reduction

**Given** an event with 20 confirmed participants and a capacity of 30,

**When** its owner changes capacity to 25,

**Then** the update is accepted.

**Verification:** Automated test.

### AC-CAP-02 — Invalid Capacity Reduction

**Given** an event with 20 confirmed participants,

**When** its owner attempts to change capacity to 19,

**Then** the update is rejected.

**And** the original capacity remains unchanged.

**Verification:** Automated test.

### AC-CAP-03 — Capacity Equal to Confirmed Count

**Given** an event with 20 confirmed participants,

**When** its owner changes capacity to 20,

**Then** the update is accepted.

**Verification:** Automated test.

### AC-CAP-04 — Invalid Capacity Values

**Given** an organizer submitting a zero, negative, or otherwise invalid capacity,

**When** the organizer attempts to save the event,

**Then** the system rejects the operation.

**Verification:** Automated validation test.

## 10. Cancelled Events

### AC-CANCEL-01 — Hide Cancelled Events

**Given** an event whose state is CANCELLED,

**When** a user browses public event listings,

**Then** the event does not appear.

**Verification:** Automated selector test.

### AC-CANCEL-02 — Preserve Student History

**Given** a student who previously registered for an event,

**When** that event is cancelled by its organizer,

**Then** the event remains visible in the student's personal history.

**And** the cancelled event state is clearly indicated.

**Verification:** Automated integration test.

### AC-CANCEL-03 — Prevent Registration for Cancelled Events

**Given** a cancelled event,

**When** a student attempts to register,

**Then** the system rejects the operation.

**Verification:** Automated service test.

### AC-CANCEL-04 — Preserve Historical Registration Records

**Given** an event with existing confirmed and waiting-list registrations,

**When** the event is cancelled,

**Then** the system preserves the historical registration records.

**And** no waiting-list promotion occurs as a consequence of event cancellation.

**And** the application consistently represents the event's cancellation in student history.

**Verification:** Automated transaction and history tests.

## 11. Organizer Participant Management

### AC-PART-01 — View Confirmed Participants

**Given** an organizer who owns an event,

**When** the organizer opens its participant list,

**Then** the system displays its confirmed participants.

**And** unauthorized users cannot access the same information.

**Verification:** Automated authorization and query tests.

### AC-PART-02 — View Ordered Waiting List

**Given** an organizer who owns an event,

**When** the organizer opens its waiting-list view,

**Then** the system displays active waiting-list participants in the correct order.

**Verification:** Automated query test.

### AC-PART-03 — View Participant Count

**Given** an organizer who owns an event,

**When** the organizer views event management information,

**Then** the system displays the correct confirmed participant count.

**Verification:** Automated test.

## 12. Administrator Operations

### AC-ADMIN-01 — Access Administration Panel

**Given** an authenticated administrator,

**When** the administrator opens the administration panel,

**Then** access is granted.

**And** non-administrative users are denied access.

**Verification:** Automated permission test.

### AC-ADMIN-02 — Manage Users

**Given** an authenticated administrator,

**When** the administrator accesses user management,

**Then** the system displays the permitted user-management operations.

**Verification:** Automated test.

### AC-ADMIN-03 — Grant Organizer Role

**Given** an administrator and an eligible user,

**When** the administrator assigns the Organizer role,

**Then** the user's application role is updated successfully.

**And** the user still has exactly one application role.

**Verification:** Automated service and database test.

## 13. Concurrency and Data Integrity

### AC-CON-01 — Concurrent Registration

**Given** an event with one remaining seat,

**When** multiple eligible students attempt to register concurrently,

**Then** no more than one new registration becomes CONFIRMED.

**And** all other eligible requests are handled according to waiting-list policy.

**And** the capacity invariant remains satisfied.

**Verification:** PostgreSQL-backed concurrency test.

### AC-CON-02 — Concurrent Duplicate Registration

**Given** a student attempting multiple registration requests for the same event concurrently,

**When** those requests are processed,

**Then** no more than one active registration exists for that student and event.

**Verification:** PostgreSQL-backed concurrency and uniqueness test.

### AC-CON-03 — Atomic Cancellation and Promotion

**Given** a confirmed registration and a non-empty waiting list,

**When** cancellation and promotion are executed,

**Then** both state transitions succeed together or neither partial change is committed.

**Verification:** Database transaction test.

### AC-CON-04 — Capacity Update Consistency

**Given** an event receiving registration requests while its organizer changes capacity,

**When** these operations execute concurrently,

**Then** the final state must satisfy:

`confirmed_count <= capacity`

**Verification:** PostgreSQL-backed concurrency test.

## 14. Internationalization and User Interface

The following criteria are additional product enhancements beyond the instructor's mandatory core requirements.

### AC-I18N-01 — Persian Interface

**Given** a user selects Persian,

**When** the user navigates the application,

**Then** the interface displays Persian text with right-to-left layout.

**Verification:** Manual UI test and browser-level test.

### AC-I18N-02 — English Interface

**Given** a user selects English,

**When** the user navigates the application,

**Then** the interface displays English text with left-to-right layout.

**Verification:** Manual UI test and browser-level test.

### AC-UI-01 — Responsive Interface

**Given** a supported desktop or mobile browser,

**When** the user accesses the application,

**Then** the main workflows remain usable without unintended horizontal overflow or inaccessible controls.

**Verification:** Responsive browser testing.

### AC-UI-02 — User Feedback

**Given** a successful or rejected user operation,

**When** the operation completes,

**Then** the system displays clear and understandable feedback.

**Verification:** Manual UI test and browser-level test.

## 15. CI/CD and Deployment Acceptance

### AC-CI-01 — Automated Test Execution

**Given** a push or pull request to the configured GitHub repository,

**When** the GitHub Actions workflow runs,

**Then** dependencies are installed, the test database is configured, migrations are applied, and automated tests are executed.

**And** the workflow reports success or failure.

**Verification:** GitHub Actions execution.

### AC-DEP-01 — Deployed Application

**Given** a completed deployment,

**When** the instructor opens the application URL,

**Then** the application is accessible and its primary workflows can be tested.

**Verification:** External deployment test.

### AC-DEP-02 — Sample Accounts and Data

**Given** an instructor testing the deployed application,

**When** the instructor follows the README instructions,

**Then** suitable sample data and test accounts are available for the Student, Organizer, and Administrator roles.

**Verification:** Deployment and documentation review.

### AC-DEP-03 — Environment Configuration

**Given** a deployment environment,

**When** the application starts,

**Then** required configuration is supplied through environment variables or an equivalent secure mechanism.

**And** secrets are not exposed in the public repository.

**Verification:** Configuration and repository security review.

## 16. Definition of Acceptance

The initial web application may be declared ready for final evaluation only when:

- All mandatory functional acceptance criteria have been verified.
- All seven business rules have automated tests.
- Role-based authorization has been tested.
- Organizer ownership restrictions have been tested.
- Concurrency-sensitive operations have been verified against PostgreSQL.
- GitHub Actions executes the automated test suite successfully.
- The application is deployed and accessible to the instructor.
- Test accounts and sample data are available.
- Required project documentation is complete.
- No known critical defect violates a mandatory requirement.

Additional features must not be used as a substitute for incomplete mandatory requirements.

---

**End of Document**