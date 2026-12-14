# Testing Strategy — Campus Events

## 1. Purpose

This document defines the testing strategy for Campus Events.

Its purpose is to ensure that the application meets the assignment requirements and behaves correctly under normal, invalid, unauthorized, and concurrent operations.

Testing is treated as an essential part of implementation, not as a final step.

The project must provide automated evidence that:

- All business rules R1–R7 are correctly implemented.
- Authentication and role-based authorization work correctly.
- Organizers cannot modify events owned by other organizers.
- Registration history is preserved correctly.
- Concurrent registrations cannot cause overbooking.
- Application behavior remains consistent with the documented requirements.

No feature should be considered complete merely because its interface appears to work.

## 2. Testing Principles

The following principles MUST be followed:

1. **Requirement Traceability:** Every mandatory requirement must map to one or more tests.
2. **Business Rule Coverage:** Every rule R1–R7 must have automated test coverage.
3. **Isolation:** Tests should avoid depending on unrelated tests or execution order.
4. **Repeatability:** The same test should produce the same result under equivalent conditions.
5. **Realistic Database Testing:** Database-dependent behavior must be tested against the intended database.
6. **Security Verification:** Authorization must be tested through actual server-side requests and service operations.
7. **Failure Testing:** Invalid operations and unauthorized actions must be tested explicitly.
8. **Regression Prevention:** Previously fixed defects must receive regression tests.
9. **Evidence-Based Completion:** A requirement is not VERIFIED until its corresponding test passes.
10. **CI Enforcement:** Automated tests must run through GitHub Actions on every push and pull request.

## 3. Testing Technology

The initial testing stack is:

| Tool | Purpose |
|---|---|
| pytest | Main test runner |
| pytest-django | Django integration |
| Django test client | HTTP and view testing |
| PostgreSQL | Production-equivalent database testing |
| pytest-cov | Test coverage reporting |
| Factory Boy or explicit fixtures | Test data creation |

The exact dependency versions must be pinned in the project dependency configuration.

## 4. Testing Levels

### 4.1 Unit Tests

Unit tests verify small components independently.

Examples:

- Model-level validation.
- Role and permission helpers.
- Business validation functions.
- Utility functions.
- Application exception behavior.

Unit tests should be fast and should not require external services unless necessary.

### 4.2 Service Tests

Service tests are the most important level for verifying business rules.

They must verify:

- Successful operations.
- Rejected operations.
- State transitions.
- Transactional behavior.
- Ownership restrictions.
- Database invariants.

Every R1–R7 rule must have at least one automated service-level test.

### 4.3 Selector Tests

Selector tests verify read-only database queries.

Examples:

- Upcoming events are returned correctly.
- Cancelled events are excluded from public discovery.
- Search by title works.
- Category filtering works.
- Confirmed participants are returned correctly.
- Waitlisted participants are ordered correctly.
- Student history includes cancelled events.

### 4.4 Integration Tests

Integration tests verify that multiple application components work together.

Examples:

- Student registration through an HTTP request.
- Event cancellation and subsequent history display.
- Login followed by access to a protected page.
- Organizer event creation followed by participant listing.
- Registration cancellation followed by automatic promotion.

### 4.5 Authorization and Security Tests

These tests verify that the server rejects unauthorized operations, even when a user manually sends a request to a protected endpoint.

Hiding a button in the interface is not sufficient authorization.

### 4.6 Concurrency Tests

Concurrency tests verify behavior when multiple database transactions attempt to modify the same event simultaneously.

These tests MUST run against PostgreSQL.

SQLite-based tests are not sufficient evidence of PostgreSQL row-level locking correctness.

### 4.7 End-to-End Tests

End-to-end tests verify important user journeys through the application interface.

Priority journeys:

1. Student creates an account and logs in.
2. Student finds an event and registers.
3. Student joins a waiting list when an event is full.
4. Student cancels a confirmed registration.
5. The first waitlisted student becomes confirmed.
6. Organizer creates and manages an event.
7. Admin grants Organizer permissions.

Browser automation may be added after the core application and service tests are stable.

## 5. Business Rule Test Matrix

### 5.1 R1 — Capacity

**Requirement:** Confirmed registrations must never exceed event capacity.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R1-T01 | Register when confirmed count is below capacity | Registration becomes CONFIRMED |
| R1-T02 | Register when confirmed count equals capacity | Registration becomes WAITLISTED |
| R1-T03 | Attempt registration after capacity is reached | Confirmed count remains unchanged |
| R1-T04 | Multiple students register concurrently near capacity | Confirmed count never exceeds capacity |

Critical invariant:

`confirmed_registrations <= event.capacity`

### 5.2 R2 — Waiting List

**Requirement:** When an event is full, new registrations must enter the end of the waiting list.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R2-T01 | First student registers after capacity is reached | Student becomes WAITLISTED |
| R2-T02 | Another student registers while the event remains full | Student joins after existing waitlisted students |
| R2-T03 | Several students join the waiting list | Queue order is deterministic |
| R2-T04 | Retrieve waitlist for an organizer | Students appear in correct order |

The waiting-list order must be deterministic, using `created_at` followed by the registration primary key.

### 5.3 R3 — Automatic Promotion

**Requirement:** When a confirmed registration is cancelled, the first eligible waitlisted student must be promoted automatically.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R3-T01 | Cancel a confirmed registration with a non-empty waitlist | First waitlisted student becomes CONFIRMED |
| R3-T02 | Cancel a confirmed registration with an empty waitlist | No promotion occurs |
| R3-T03 | Cancel a waitlisted registration | Confirmed count does not change |
| R3-T04 | Cancel a confirmed registration with multiple waitlisted students | Only the first eligible student is promoted |
| R3-T05 | Cancel a registration for an already cancelled event | Operation is rejected or handled according to the defined event-cancellation policy; no promotion occurs |

The operation must be atomic: cancellation and promotion must not leave the database in a partially updated state.

### 5.4 R4 — No Duplicate Registrations

**Requirement:** A student may have at most one active registration per event.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R4-T01 | Student registers for an event for the first time | Registration succeeds |
| R4-T02 | Same student registers again while CONFIRMED | Duplicate is rejected |
| R4-T03 | Same student registers again while WAITLISTED | Duplicate is rejected |
| R4-T04 | Student cancels and attempts to register again | Behavior follows the documented re-registration policy |
| R4-T05 | Concurrent duplicate registration requests | At most one active registration exists |

The database constraint must act as a final safeguard against duplicate active registrations.

### 5.5 R5 — Past Events

**Requirement:** Registration and cancellation are forbidden after the event start time.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R5-T01 | Register before event start | Operation may succeed if other conditions are satisfied |
| R5-T02 | Register exactly at event start | Operation is rejected |
| R5-T03 | Register after event start | Operation is rejected |
| R5-T04 | Cancel registration before event start | Operation may succeed if other conditions are satisfied |
| R5-T05 | Cancel registration exactly at event start | Operation is rejected |
| R5-T06 | Cancel registration after event start | Operation is rejected |

Tests must use controlled time rather than depend on the actual execution time.

### 5.6 R6 — Reducing Capacity

**Requirement:** An organizer cannot reduce capacity below the number of confirmed registrations.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R6-T01 | Reduce capacity while new capacity remains above confirmed count | Update succeeds |
| R6-T02 | Set capacity equal to confirmed count | Update succeeds |
| R6-T03 | Set capacity below confirmed count | Update is rejected |
| R6-T04 | Attempt to reduce capacity concurrently with registration | Capacity and registration invariants remain valid |
| R6-T05 | Non-owner attempts capacity modification | Operation is rejected |

### 5.7 R7 — Cancelled Events

**Requirement:** Cancelled events disappear from public discovery but remain in student history.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R7-T01 | Organizer cancels an active event | Event status becomes CANCELLED |
| R7-T02 | Search public events after cancellation | Cancelled event is excluded |
| R7-T03 | Student views My Events after cancellation | Historical event remains visible |
| R7-T04 | Student opens cancelled event details | Event cancellation is clearly displayed |
| R7-T05 | Student attempts registration for cancelled event | Operation is rejected |
| R7-T06 | Event cancellation occurs while students are waitlisted | No automatic promotion occurs |

Event cancellation must not erase historical registration records or incorrectly convert event cancellation into a student-initiated cancellation.

## 6. Authentication Test Matrix

| Test ID | Scenario | Expected Result |
|---|---|---|
| AUTH-T01 | Register with valid information | Account is created |
| AUTH-T02 | Register with an existing email | Duplicate account is rejected |
| AUTH-T03 | Login with valid credentials | User is authenticated |
| AUTH-T04 | Login with invalid credentials | Authentication fails safely |
| AUTH-T05 | Logout | User session is terminated |
| AUTH-T06 | Access protected page without login | Request is redirected or rejected |
| AUTH-T07 | Inactive user attempts login | Access is denied |

Authentication must use Django's established security mechanisms rather than custom password handling.

## 7. Role-Based Authorization Test Matrix

### 7.1 Student

| Test ID | Scenario | Expected Result |
|---|---|---|
| RBAC-ST01 | Student browses active events | Allowed |
| RBAC-ST02 | Student registers for eligible event | Allowed |
| RBAC-ST03 | Student creates an event | Denied |
| RBAC-ST04 | Student accesses admin panel | Denied |
| RBAC-ST05 | Student views another student's private history | Denied |

### 7.2 Organizer

| Test ID | Scenario | Expected Result |
|---|---|---|
| RBAC-OR01 | Organizer creates an event | Allowed |
| RBAC-OR02 | Organizer updates own event | Allowed |
| RBAC-OR03 | Organizer cancels own event | Allowed |
| RBAC-OR04 | Organizer modifies another organizer's event | Denied |
| RBAC-OR05 | Organizer views own event participants | Allowed |
| RBAC-OR06 | Organizer views another organizer's private participant list | Denied |
| RBAC-OR07 | Organizer accesses admin-only user management | Denied |

### 7.3 Admin

| Test ID | Scenario | Expected Result |
|---|---|---|
| RBAC-AD01 | Admin accesses application administration panel | Allowed |
| RBAC-AD02 | Admin views users | Allowed |
| RBAC-AD03 | Admin grants Organizer role | Allowed |
| RBAC-AD04 | Non-admin attempts to grant Organizer role | Denied |
| RBAC-AD05 | Admin operation violates an explicit integrity rule | Rejected |

All authorization tests must verify server-side behavior.

## 8. Event Management Test Matrix

| Test ID | Scenario | Expected Result |
|---|---|---|
| EVT-T01 | Create event with valid information | Event is created |
| EVT-T02 | Create event with invalid capacity | Validation fails |
| EVT-T03 | Create event with invalid date range | Validation fails |
| EVT-T04 | Update event title and description | Changes are persisted |
| EVT-T05 | Set event end time before start time | Validation fails |
| EVT-T06 | Search by event title | Matching results are returned |
| EVT-T07 | Filter by category | Only matching events are returned |
| EVT-T08 | Browse public events | Only eligible future active events are displayed |
| EVT-T09 | View remaining capacity | Correct remaining capacity is displayed |

## 9. Selector Test Matrix

Selectors must be tested independently from presentation logic.

Required scenarios:

- Upcoming events are filtered correctly.
- Cancelled events are excluded from public discovery.
- Title search is case-insensitive where supported by the chosen search implementation.
- Category filtering returns correct results.
- Remaining capacity is calculated from the correct confirmed-registration count.
- Student history includes relevant historical registrations.
- Organizer dashboard includes only events owned by that organizer.
- Confirmed participants are returned correctly.
- Waiting-list records use deterministic ordering.
- Cancelled event history is preserved.

## 10. Concurrency Testing Strategy

Concurrency testing is critical because event capacity is a shared resource.

### 10.1 Database Requirements

Concurrency tests MUST use PostgreSQL and real database transactions.

Use pytest-django transactional database support, such as:

`@pytest.mark.django_db(transaction=True)`

Where concurrent execution is required:

- Use independent database connections for concurrent workers.
- Use synchronization barriers to coordinate simultaneous attempts.
- Ensure each worker operates within its own transaction.
- Close or clean up connections appropriately.
- Avoid relying on SQLite behavior.

### 10.2 Required Scenarios

**Scenario A — Capacity Boundary**

Given:

- Event capacity: 10
- Confirmed registrations: 9
- Multiple students attempting registration simultaneously

Expected:

- Exactly one additional registration can become CONFIRMED.
- Remaining eligible requests become WAITLISTED.
- Confirmed registrations never exceed 10.

**Scenario B — Concurrent Duplicate Registration**

Given:

- One student.
- One active event.
- Multiple simultaneous registration requests.

Expected:

- At most one active registration exists for that student and event.

**Scenario C — Cancellation and Promotion**

Given:

- A full event.
- At least one confirmed registration.
- At least one waitlisted student.

Expected:

- Cancellation and promotion execute atomically.
- Exactly one eligible waitlisted student is promoted.
- The confirmed count remains within capacity.

**Scenario D — Capacity Modification and Registration**

Given:

- An event with active registrations.
- An organizer changing capacity.
- A student registering concurrently.

Expected:

- Both operations respect the same event-level locking strategy.
- The final state satisfies the capacity invariant.

Concurrency tests must fail if the application permits an invalid final state, even if the individual HTTP requests appear successful.

## 11. Internationalization and UI Tests

The application must support Persian and English.

Required tests:

- Persian language selection displays Persian translations.
- Persian pages use right-to-left direction.
- English pages use left-to-right direction.
- Language selection persists according to the selected implementation.
- Navigation remains usable on mobile and desktop viewports.
- Form validation messages are understandable in the active language.
- Important workflows remain accessible without relying exclusively on visual styling.

Visual regression testing may be added after the primary interface stabilizes.

## 12. Test Data and Fixtures

Test data should be created through reusable factories or fixtures.

Common test objects:

- Student user.
- Organizer user.
- Admin user.
- Active event with available capacity.
- Full event.
- Cancelled event.
- Past event.
- Event with confirmed registrations.
- Event with an ordered waiting list.

Fixtures should avoid sharing mutable state between tests.

Tests should use explicit setup data rather than depend on manually created local database records.

## 13. Time-Dependent Testing

Tests involving event dates must not depend on the actual current time.

Use a controlled clock or time-freezing mechanism where appropriate.

Test:

- Before event start.
- Exactly at event start.
- After event start.
- Event end time.
- Future and past event filtering.

Timezone-aware datetimes must be used consistently.

## 14. Coverage and Quality Gates

Test coverage is a useful quality indicator, but it does not prove correctness by itself.

Initial quality gates:

- Every rule R1–R7 has automated tests.
- Every required role restriction has automated tests.
- Critical service operations have success and failure tests.
- Concurrency tests run against PostgreSQL.
- No known failing automated tests are accepted.
- New defects receive regression tests.
- Critical application paths are reviewed for missing test cases.

A numerical coverage target may be adopted after the initial test suite exists. Coverage percentage must not replace meaningful assertions or scenario coverage.

## 15. Test Execution Commands

The project should provide one documented command for running the complete automated test suite.

The intended command is:

`pytest`

Additional commands may include:

`pytest -v`

`pytest --cov=apps --cov-report=term-missing`

The final README must document the actual verified command and required environment configuration.

Do not document a command as verified until it has been executed successfully in the project environment.

## 16. Continuous Integration

GitHub Actions must run the test suite automatically on every push and pull request.

The workflow must:

1. Check out the repository.
2. Set up the supported Python version.
3. Start PostgreSQL.
4. Install pinned dependencies.
5. Configure database environment variables.
6. Apply migrations.
7. Run automated tests.
8. Publish the workflow result.

The CI environment must use the same database engine for concurrency verification as the intended production environment.

A failed required test must result in a failed workflow.

## 17. Test Evidence and Traceability

Test IDs must remain consistent with:

- `SRS.md`
- `BUSINESS_RULES.md`
- `ACCEPTANCE_CRITERIA.md`
- `TRACEABILITY_MATRIX.md`

The traceability matrix must be updated as tests are implemented.

For each test, record:

- Test ID.
- Requirement or business rule.
- Test module and function.
- Test environment.
- Execution result.
- Verification status.

A test must not be marked VERIFIED unless it has actually passed.

## 18. Definition of Testing Completion

The testing strategy is considered implemented when:

- Automated tests exist for R1–R7.
- Authentication tests pass.
- Student, Organizer, and Admin authorization tests pass.
- Organizer ownership restrictions are verified.
- Duplicate registration prevention is verified.
- Automatic waitlist promotion is verified.
- Cancelled-event history is verified.
- PostgreSQL concurrency tests pass.
- CI executes the required test suite successfully.
- Test evidence is reflected in the traceability matrix.

**Document status:** Testing strategy specification  
**Implementation status:** Not yet verified