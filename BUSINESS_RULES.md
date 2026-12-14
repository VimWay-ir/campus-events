# Business Rules Specification

## Campus Events

**Document Version:** 1.0  
**Status:** Baseline  
**Related Document:** SRS.md

---

## 1. Purpose

This document defines the business rules governing event management, student registration, capacity enforcement, waiting-list operations, and event cancellation in Campus Events.

These rules represent the core domain behavior of the application and must be enforced on the server side.

All business rules must be implemented in the Service Layer and verified through automated tests.

## 2. Core Domain Concepts

### 2.1 User Roles

The system supports exactly three application roles:

- STUDENT
- ORGANIZER
- ADMIN

Each user must have exactly one application role.

### 2.2 Registration States

A registration may have one of the following states:

| Status | Meaning |
|---|---|
| CONFIRMED | The student has secured an event seat. |
| WAITLISTED | The student is waiting for an available seat. |
| CANCELLED | The registration has been cancelled. |

Only CONFIRMED registrations consume event capacity.

WAITLISTED and CANCELLED registrations do not consume confirmed capacity.

### 2.3 Event States

An event must support at least the following lifecycle states:

- ACTIVE
- CANCELLED

An event's temporal status is determined by its start and end datetime.

Event cancellation is a separate state from whether an event has already started or ended.

### 2.4 Capacity Definitions

For an event:

- `capacity`: Maximum permitted number of confirmed participants.
- `confirmed_count`: Number of CONFIRMED registrations.
- `remaining_capacity`: `capacity - confirmed_count`.

The following invariant must always hold:

`0 <= confirmed_count <= capacity`

---

## 3. R1 — Capacity Enforcement

**Rule ID:** BR-01  
**Original Requirement:** R1  
**Priority:** Critical

### 3.1 Description

The number of confirmed registrations for an event must never exceed its configured capacity.

### 3.2 Preconditions

- The event exists.
- The event is not cancelled.
- The event has not started.
- The requesting user is an eligible student.
- The student does not already have an active registration.

### 3.3 Expected Behavior

When a student requests registration:

1. The system starts a database transaction.
2. The system obtains an appropriate lock on the event record.
3. The system verifies event eligibility.
4. The system checks the current confirmed participant count.
5. If capacity is available, the registration becomes CONFIRMED.
6. Otherwise, the registration is handled by R2.

### 3.4 Invariants

- Confirmed registrations must never exceed capacity.
- Capacity must never become negative.
- Concurrent registration requests must preserve the capacity invariant.

### 3.5 Acceptance Scenarios

**Scenario A — Available Capacity**

Given an event with capacity 10 and 9 confirmed participants,

when an eligible student registers,

then the registration becomes CONFIRMED and the confirmed count becomes 10.

**Scenario B — Full Capacity**

Given an event with capacity 10 and 10 confirmed participants,

when another eligible student registers,

then the system must not create an additional confirmed seat.

The registration must follow R2.

**Scenario C — Concurrent Registration**

Given an event with one remaining seat,

when multiple eligible students submit registration requests concurrently,

then no more than one new registration may become CONFIRMED.

---

## 4. R2 — Waiting-List Management

**Rule ID:** BR-02  
**Original Requirement:** R2  
**Priority:** Critical

### 4.1 Description

When an event has no remaining capacity, eligible new registrations must be placed at the end of the event's waiting list.

### 4.2 Preconditions

- The event is active and has not started.
- The requesting user is an eligible student.
- The student has no existing active registration.
- The event has no available confirmed capacity.

### 4.3 Expected Behavior

- The system creates a WAITLISTED registration.
- The registration is placed after all existing waiting-list entries.
- Waiting-list order must be deterministic.
- The student's position must be calculated from the current active waiting-list order.

### 4.4 Ordering Policy

Waiting-list order must use registration creation time with a stable unique tie-breaker.

The system must not depend exclusively on timestamps because multiple registrations may share the same timestamp precision.

A monotonically increasing registration identifier may be used as the secondary ordering key.

### 4.5 Acceptance Scenarios

**Scenario A — First Waiting-List Entry**

Given an event is full and has no waiting-list entries,

when a student registers,

then the student becomes the first waiting-list participant.

**Scenario B — Ordered Waiting List**

Given three students are already waiting,

when another student registers,

then the new student is placed after the existing three students.

**Scenario C — Position Calculation**

Given five active waiting-list registrations,

when a student requests their waiting-list position,

then the system returns their current position based on the authoritative ordering.

---

## 5. R3 — Automatic Promotion

**Rule ID:** BR-03  
**Original Requirement:** R3  
**Priority:** Critical

### 5.1 Description

When a confirmed registration is successfully cancelled, the first eligible waiting-list participant must be promoted automatically.

### 5.2 Preconditions

- The event is not cancelled.
- The event has not started.
- The target registration belongs to the event.
- The target registration is currently CONFIRMED.

### 5.3 Expected Behavior

Within one database transaction:

1. Lock the event record.
2. Verify the cancellation is permitted.
3. Change the confirmed registration to CANCELLED.
4. Find the first active WAITLISTED registration.
5. Promote that registration to CONFIRMED.
6. Commit the transaction.

If no waiting-list participant exists, the event simply retains one available seat.

### 5.4 Important Constraints

- Promotion must preserve waiting-list order.
- Only one participant may be promoted for one released seat.
- A participant must never be promoted more than once.
- Cancellation and promotion must be atomic.
- If the transaction fails, partial state changes must not remain.

### 5.5 Acceptance Scenarios

**Scenario A — Automatic Promotion**

Given an event has one confirmed participant and two waiting-list participants,

when the confirmed participant cancels,

then the first waiting-list participant becomes CONFIRMED.

**Scenario B — Empty Waiting List**

Given an event has no waiting-list participants,

when a confirmed registration is cancelled,

then the registration becomes CANCELLED and one seat becomes available.

**Scenario C — Cancellation of a Waitlisted Registration**

Given a student has WAITLISTED status,

when the student cancels,

then their registration becomes CANCELLED without promoting another participant.

---

## 6. R4 — Duplicate Registration Prevention

**Rule ID:** BR-04  
**Original Requirement:** R4  
**Priority:** Critical

### 6.1 Description

A student must not have more than one active registration for the same event.

An active registration means a registration with either:

- CONFIRMED status.
- WAITLISTED status.

### 6.2 Expected Behavior

Before creating a registration, the system must check whether the student already has an active registration for that event.

If an active registration exists, the operation must be rejected with an understandable validation error.

### 6.3 Data Integrity

Application-level validation alone is insufficient.

The database must enforce the active-registration uniqueness rule where supported.

A conditional unique constraint over the student and event fields, applying to CONFIRMED and WAITLISTED statuses, should be considered.

### 6.4 Re-registration Policy

A student whose previous registration is CANCELLED may register again if:

- The event is still eligible for registration.
- The student has no other active registration.
- All other business rules are satisfied.

A new registration must be created as a new registration record so that registration history is preserved.

### 6.5 Acceptance Scenarios

**Scenario A — Duplicate Confirmed Registration**

Given a student is already CONFIRMED,

when the student attempts to register again,

then the request must be rejected.

**Scenario B — Duplicate Waiting-List Registration**

Given a student is already WAITLISTED,

when the student attempts to register again,

then the request must be rejected.

**Scenario C — Registration After Cancellation**

Given a student's previous registration is CANCELLED,

when the student registers again for an eligible event,

then a new registration may be created.

---

## 7. R5 — Past Event Restrictions

**Rule ID:** BR-05  
**Original Requirement:** R5  
**Priority:** High

### 7.1 Description

Registration and registration cancellation must be forbidden once an event has started.

### 7.2 Time Boundary

The authoritative eligibility condition is:

`current_time < event.start_datetime`

At or after the event start time, registration and cancellation are forbidden.

All datetime comparisons must use timezone-aware values and a consistent server-side time reference.

### 7.3 Expected Behavior

The system must reject:

- New registrations after the event starts.
- Cancellation of confirmed registrations after the event starts.
- Cancellation of waiting-list registrations after the event starts.

The rule must be enforced by backend services regardless of frontend behavior.

### 7.4 Acceptance Scenarios

**Scenario A — Before Event Start**

Given the current time is before the event start time,

when an eligible student registers,

then registration may proceed under R1 and R2.

**Scenario B — At Event Start**

Given the current time equals the event start time,

when a student attempts registration,

then the operation must be rejected.

**Scenario C — After Event Start**

Given the event has already started,

when a student attempts to cancel a registration,

then the operation must be rejected.

---

## 8. R6 — Capacity Reduction Protection

**Rule ID:** BR-06  
**Original Requirement:** R6  
**Priority:** High

### 8.1 Description

An organizer must not reduce event capacity below the current number of confirmed participants.

### 8.2 Preconditions

- The event exists.
- The requesting user owns the event.
- The event is not cancelled.
- The requested capacity is valid.

### 8.3 Expected Behavior

When an organizer updates event capacity:

1. The system verifies event ownership.
2. The system obtains the required event lock.
3. The system retrieves the current confirmed participant count.
4. The system compares the requested capacity with that count.
5. If requested capacity is lower, the update is rejected.
6. Otherwise, the update is permitted.

### 8.4 Invariant

`new_capacity >= confirmed_count`

### 8.5 Acceptance Scenarios

**Scenario A — Valid Reduction**

Given an event has capacity 30 and 20 confirmed participants,

when the organizer changes capacity to 25,

then the update is accepted.

**Scenario B — Invalid Reduction**

Given an event has capacity 30 and 20 confirmed participants,

when the organizer changes capacity to 15,

then the update is rejected.

**Scenario C — Capacity Equal to Confirmed Count**

Given an event has 20 confirmed participants,

when the organizer changes capacity to 20,

then the update is accepted.

---

## 9. R7 — Cancelled Event Handling

**Rule ID:** BR-07  
**Original Requirement:** R7  
**Priority:** High

### 9.1 Description

Cancelled events must be excluded from public event listings while remaining visible in students' event histories with a cancelled status.

### 9.2 Expected Behavior

When an organizer cancels an event they own:

- The event's state becomes CANCELLED.
- The event is removed from public event discovery.
- New registrations are forbidden.
- Existing registrations remain available for historical records.
- Students can still see the cancelled event in their personal event history.
- The event's cancellation status must be clearly displayed.

### 9.3 Registration State Handling

When an event is cancelled, all its active registrations must stop being treated as active participation.

The implementation must preserve the fact that the event was cancelled and must not automatically promote waiting-list participants.

The exact representation of historical registration state must be consistent with the domain model and documented in the implementation.

### 9.4 Acceptance Scenarios

**Scenario A — Public Listing**

Given an event is cancelled,

when a user browses public events,

then the event must not appear.

**Scenario B — Student History**

Given a student previously registered for an event,

when that event is cancelled,

then the student must still see it in their event history with a cancelled indication.

**Scenario C — New Registration**

Given an event is cancelled,

when a student attempts to register,

then the operation must be rejected.

---

## 10. Transaction and Concurrency Policy

Registration, cancellation, automatic promotion, and capacity modification are concurrency-sensitive operations.

The implementation must follow these principles:

1. Use PostgreSQL transactions for multi-step state changes.
2. Lock the event record before evaluating or modifying capacity-sensitive state.
3. Use a consistent lock ordering to reduce deadlock risk.
4. Perform relevant reads and writes within the transaction.
5. Use database constraints as a final integrity safeguard.
6. Keep business operations inside the Services Layer.
7. Verify concurrency behavior with database-backed automated tests.

The event record should act as the primary coordination point for operations affecting the same event.

A transaction must not commit an inconsistent combination of registration states.

---

## 11. Business Rule Test Matrix

| Rule | Minimum Required Test |
|---|---|
| R1 | Confirmed registrations never exceed capacity. |
| R2 | Full event registrations enter the end of the waiting list. |
| R3 | Cancelling a confirmed registration promotes the first waiting participant. |
| R4 | Duplicate active registration is rejected. |
| R5 | Registration and cancellation are rejected after event start. |
| R6 | Capacity cannot be reduced below confirmed participant count. |
| R7 | Cancelled events disappear from public listings but remain in student history. |

Additional integration tests must cover:

- Concurrent registration requests.
- Concurrent cancellation and registration.
- Duplicate registration attempts under concurrency.
- Automatic promotion when a confirmed registration is cancelled.
- Event cancellation with existing confirmed and waiting-list registrations.

---

## 12. Implementation Governance

All business rules must be implemented in the Services Layer.

Views, templates, and frontend JavaScript must never be the sole enforcement point for a business rule.

Every rule must:

- Have a clearly identifiable service operation.
- Be covered by automated tests.
- Preserve database integrity.
- Return understandable errors when an operation is rejected.
- Be reviewed for concurrency and authorization implications.

Any change to a business rule must be reflected in this document, the SRS, relevant tests, and the requirements traceability matrix.

---

**End of Document**