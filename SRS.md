# Software Requirements Specification (SRS)

## Campus Events

**Document Version:** 1.0  
**Project:** Campus Events — University Event Management and Registration Platform  
**Status:** Baseline Requirements  
**Primary Platform:** Responsive Web Application

---

## 1. Introduction

### 1.1 Purpose

This document defines the functional and non-functional requirements of Campus Events, a university event management and registration platform.

It establishes a shared reference for requirements analysis, architecture, implementation, testing, and acceptance verification.

The system must satisfy the university project specification while maintaining reliability, security, usability, and maintainability.

### 1.2 Scope

Campus Events enables university students to discover events and manage registrations, organizers to manage their own events and participants, and administrators to manage users and application roles.

The system provides:

- Event discovery and search.
- Category-based event filtering.
- Event details and capacity information.
- Student registration and cancellation.
- Waiting-list management.
- Automatic promotion from waiting lists.
- Organizer event management.
- Participant and waiting-list views.
- User and role administration.
- Authentication and authorization.

The primary deliverable is a responsive web application accessible through desktop and mobile browsers.

### 1.3 Intended Audience

This document is intended for:

- Project developers.
- Software engineering reviewers.
- AI-assisted coding agents.
- Test engineers.
- University instructors and evaluators.

### 1.4 Definitions

| Term | Definition |
|---|---|
| Student | A user who discovers events and registers for them. |
| Organizer | A user who creates and manages their own events. |
| Administrator | A user who manages application users and roles. |
| Event | A university activity available for student participation. |
| Registration | A student's participation request for an event. |
| Confirmed | A registration that occupies an available event seat. |
| Waitlisted | A registration waiting for an available seat. |
| Cancelled | An event or registration that has been cancelled. |
| Capacity | Maximum number of confirmed participants allowed for an event. |

---

## 2. Overall Description

### 2.1 Product Perspective

Campus Events is a web-based application with a centralized database and role-based access control.

The application will use a layered architecture with a dedicated Service Layer for business operations.

### 2.2 User Classes

#### Student

Students can:

- Browse upcoming public events.
- Search events by title.
- Filter events by category.
- View event details and remaining capacity.
- Register for eligible events.
- Cancel eligible registrations.
- View registration status.
- View their waiting-list position.
- Access their personal event history.

#### Organizer

Organizers can:

- Create events.
- View events they own.
- Edit their own events.
- Cancel their own events.
- View participant counts.
- View confirmed participants.
- View the ordered waiting list.

Organizers must not modify or cancel events owned by other organizers.

#### Administrator

Administrators can:

- Access the administration panel.
- View and manage users.
- Assign the Organizer role to eligible users.
- Manage application-level user roles.

Each user must have exactly one application role.

### 2.3 Operating Environment

The application must support:

- Modern desktop web browsers.
- Modern mobile web browsers.
- A server-side application environment.
- PostgreSQL as the primary database.

The application must remain usable on different screen sizes.

### 2.4 Assumptions and Dependencies

- Users have access to a supported web browser.
- Users must authenticate before accessing protected operations.
- Each event has one owning organizer.
- The database is the authoritative source of registration and capacity information.
- Server-side validation is mandatory.
- The application uses a consistent server-side time reference for event eligibility checks.

---

## 3. Functional Requirements

Requirements are assigned unique identifiers to support traceability and testing.

### 3.1 Authentication and User Management

| ID | Requirement | Priority |
|---|---|---|
| FR-AUTH-01 | The system shall allow users to create an account. | Must |
| FR-AUTH-02 | The system shall allow registered users to log in. | Must |
| FR-AUTH-03 | The system shall allow authenticated users to log out. | Must |
| FR-AUTH-04 | The system shall associate each user with exactly one application role. | Must |
| FR-AUTH-05 | The system shall restrict protected operations according to user roles. | Must |
| FR-ADMIN-01 | The administrator shall be able to access the administration panel. | Must |
| FR-ADMIN-02 | The administrator shall be able to view and manage users. | Must |
| FR-ADMIN-03 | The administrator shall be able to grant the Organizer role to users. | Must |

### 3.2 Event Management

| ID | Requirement | Priority |
|---|---|---|
| FR-EVT-01 | An organizer shall be able to create an event. | Must |
| FR-EVT-02 | An event shall contain a title, description, category, start datetime, end datetime, venue, and capacity. | Must |
| FR-EVT-03 | An organizer shall be able to edit only events they own. | Must |
| FR-EVT-04 | An organizer shall be able to cancel only events they own. | Must |
| FR-EVT-05 | The system shall validate event data before saving it. | Must |
| FR-EVT-06 | The system shall prevent capacity from being reduced below the current confirmed participant count. | Must |

Supported event categories:

- Workshop
- Seminar
- Competition
- Scientific Visit
- Other

### 3.3 Event Discovery

| ID | Requirement | Priority |
|---|---|---|
| FR-DISC-01 | The system shall display upcoming, non-cancelled events to users. | Must |
| FR-DISC-02 | Users shall be able to search events by title. | Must |
| FR-DISC-03 | Users shall be able to filter events by category. | Must |
| FR-DISC-04 | The event listing shall display available capacity information. | Must |
| FR-DISC-05 | Users shall be able to view an event's complete details. | Must |

### 3.4 Student Registration

| ID | Requirement | Priority |
|---|---|---|
| FR-REG-01 | An authenticated student shall be able to register for an eligible event. | Must |
| FR-REG-02 | The system shall confirm a registration when capacity is available. | Must |
| FR-REG-03 | The system shall add a registration to the waiting list when the event is full. | Must |
| FR-REG-04 | The system shall prevent duplicate active registrations for the same student and event. | Must |
| FR-REG-05 | A student shall be able to cancel an eligible registration. | Must |
| FR-REG-06 | The system shall display the current registration status to the student. | Must |
| FR-REG-07 | The system shall display the student's current waiting-list position when applicable. | Must |

### 3.5 Waiting-List Management

| ID | Requirement | Priority |
|---|---|---|
| FR-WL-01 | The system shall maintain an ordered waiting list for each event. | Must |
| FR-WL-02 | New registrations for full events shall be placed at the end of the waiting list. | Must |
| FR-WL-03 | When a confirmed registration is cancelled, the first eligible waiting-list participant shall be promoted automatically. | Must |
| FR-WL-04 | The system shall preserve waiting-list order during promotion. | Must |

### 3.6 Personal Event Management

| ID | Requirement | Priority |
|---|---|---|
| FR-MY-01 | Students shall be able to view their event registrations. | Must |
| FR-MY-02 | Students shall be able to view the status of each registration. | Must |
| FR-MY-03 | Cancelled events shall remain visible in the relevant student's event history. | Must |
| FR-MY-04 | Organizers shall be able to view their own events. | Must |
| FR-MY-05 | Organizers shall be able to view participant counts for their events. | Must |

### 3.7 Participant Management

| ID | Requirement | Priority |
|---|---|---|
| FR-PART-01 | Organizers shall be able to view confirmed participants for their own events. | Must |
| FR-PART-02 | Organizers shall be able to view the ordered waiting list for their own events. | Must |
| FR-PART-03 | Participant information shall not be exposed to unauthorized users. | Must |

---

## 4. Business Rules

The following rules are mandatory and must be enforced on the server side.

| ID | Rule | Expected Behavior |
|---|---|---|
| BR-01 / R1 | Capacity Enforcement | Confirmed registrations must never exceed event capacity. |
| BR-02 / R2 | Waiting List | When an event is full, a new eligible registration is placed at the end of the waiting list. |
| BR-03 / R3 | Automatic Promotion | Cancelling a confirmed registration promotes the first eligible waiting-list participant. |
| BR-04 / R4 | Duplicate Prevention | A student cannot have more than one active registration for the same event. |
| BR-05 / R5 | Past Event Restrictions | Registration and cancellation are forbidden after the event starts. |
| BR-06 / R6 | Capacity Reduction | An organizer cannot reduce capacity below the number of confirmed participants. |
| BR-07 / R7 | Cancelled Events | Cancelled events disappear from public listings but remain visible in student event history with a cancelled status. |

All seven rules must have automated tests.

---

## 5. External Interface Requirements

### 5.1 User Interface

The web interface must provide:

- Clear navigation based on user role.
- Event listing and detail pages.
- Registration and cancellation actions.
- Registration status indicators.
- Organizer event management pages.
- Participant and waiting-list views.
- An administration interface.

### 5.2 Database Interface

The application shall use PostgreSQL as its primary relational database.

Database access shall be managed through Django ORM and the defined data-access layer.

### 5.3 Browser Interface

The application shall be accessible through modern desktop and mobile browsers.

---

## 6. Non-Functional Requirements

### 6.1 Security

| ID | Requirement |
|---|---|
| NFR-SEC-01 | All protected operations shall require appropriate server-side authorization. |
| NFR-SEC-02 | Users shall not access resources outside their permitted role and ownership scope. |
| NFR-SEC-03 | Passwords shall be handled using Django's secure password-hashing mechanisms. |
| NFR-SEC-04 | Secrets and database credentials shall not be committed to the repository. |
| NFR-SEC-05 | All user-submitted data shall be validated on the server. |

### 6.2 Reliability and Data Integrity

| ID | Requirement |
|---|---|
| NFR-REL-01 | Capacity-sensitive operations shall use database transactions. |
| NFR-REL-02 | Concurrent registrations shall not cause overbooking. |
| NFR-REL-03 | Registration state transitions shall preserve data consistency. |
| NFR-REL-04 | Database constraints shall protect critical integrity requirements where appropriate. |

### 6.3 Maintainability

| ID | Requirement |
|---|---|
| NFR-MNT-01 | Presentation, business logic, and data access shall remain separated. |
| NFR-MNT-02 | Business rules shall be implemented in the Service Layer. |
| NFR-MNT-03 | Reusable read operations shall be organized in Selectors. |
| NFR-MNT-04 | Critical functionality shall have automated tests. |
| NFR-MNT-05 | Architecture and operational decisions shall be documented. |

### 6.4 Usability and Responsiveness

| ID | Requirement |
|---|---|
| NFR-UX-01 | The application shall provide a responsive interface for desktop and mobile browsers. |
| NFR-UX-02 | Users shall receive understandable validation and operation feedback. |
| NFR-UX-03 | Navigation and actions shall be consistent with the user's role. |

### 6.5 Performance

| ID | Requirement |
|---|---|
| NFR-PERF-01 | Event discovery queries shall avoid unnecessary database operations. |
| NFR-PERF-02 | Participant and waiting-list queries shall support appropriate filtering and ordering. |
| NFR-PERF-03 | Database indexes shall be introduced where justified by query patterns. |

Specific response-time targets will be established after the deployment environment and expected workload are defined.

---

## 7. Internationalization Requirements

The project includes bilingual support as an additional product enhancement.

| ID | Requirement |
|---|---|
| I18N-01 | The interface shall support Persian. |
| I18N-02 | The interface shall support English. |
| I18N-03 | Users shall be able to select their preferred interface language. |
| I18N-04 | Persian pages shall use right-to-left layout. |
| I18N-05 | English pages shall use left-to-right layout. |

---

## 8. Constraints and Technical Decisions

The initial implementation is based on the following technical decisions:

- Backend: Python 3.11 and Django 5.2.
- Database: PostgreSQL.
- Data access: Django ORM.
- Frontend: HTML, CSS, JavaScript, and Bootstrap 5.
- Testing: pytest and pytest-django.
- Containerization: Docker and Docker Compose.
- CI: GitHub Actions.

The architecture shall follow an MVC-oriented structure enhanced by a Service Layer and Selectors.

The primary web application must be completed and verified before beginning the planned Android Hybrid application.

---

## 9. Acceptance Criteria

The system will be considered functionally acceptable when the following conditions are verified:

1. Users can register, log in, and log out.
2. Each user has exactly one application role.
3. Students can discover, search, and filter upcoming events.
4. Students can register for events and view their registration status.
5. Full events maintain an ordered waiting list.
6. Cancellation of a confirmed registration triggers automatic promotion.
7. Duplicate active registrations are prevented.
8. Registration and cancellation are blocked after an event starts.
9. Organizers can manage only their own events.
10. Organizers can view confirmed participants and waiting lists.
11. Administrators can manage users and grant Organizer privileges.
12. Cancelled events are excluded from public listings but retained in student history.
13. All seven mandatory business rules have automated tests.
14. Concurrent registration tests verify that capacity is never exceeded.
15. GitHub Actions runs the automated test suite.
16. The application can be deployed and tested by the instructor.
17. Documentation and test accounts are available in the repository.

---

## 10. Out of Scope for the Initial Web Release

The following items are not part of the mandatory initial web release:

- Native iOS application.
- Online payment processing.
- Ticket purchasing.
- External calendar synchronization.
- Push notifications.
- Advanced recommendation systems.
- Analytics dashboards beyond the required participant information.

These features may be considered in future versions if time and project scope permit.

---

## 11. Traceability and Change Management

Each functional and non-functional requirement must be traceable to its implementation and verification artifacts.

The project shall maintain a requirements traceability matrix connecting:

- Requirement ID.
- Related architecture component.
- Implementation location.
- Test case.
- Verification status.

Any change to a mandatory requirement must be documented and reviewed before implementation.

---

**End of Document**