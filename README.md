# Campus Events

**A University Event Management and Registration Platform**

Campus Events is a web-based platform designed to simplify how universities organize events and how students discover, register for, and participate in them.

The platform provides dedicated experiences for students, event organizers, and administrators, with a focus on reliable registration, capacity management, and an organized waiting-list system.

## Project Status

**Currently in development.**

This project is being developed as part of a practical software engineering assignment, following structured requirements analysis, architecture design, implementation, and testing practices.

## Key Features

- Browse, search, and filter upcoming university events.
- View event details, schedules, venues, and available capacity.
- Register for events and cancel eligible registrations.
- Automatically manage waiting lists and participant promotion.
- Create and manage events.
- View confirmed participants and waiting lists.
- Manage users and application roles.
- Enforce role-based access control.

## User Roles

| Role | Main Responsibilities |
|---|---|
| **Student** | Discover events, register, cancel registrations, and track participation status. |
| **Organizer** | Create and manage own events and monitor participants. |
| **Administrator** | Manage users and assign organizer privileges. |

## Core Business Rules

The system is designed to enforce seven essential business rules:

1. **Capacity Enforcement:** Confirmed registrations must never exceed event capacity.
2. **Waiting List:** Students registering for full events are added to the end of the waiting list.
3. **Automatic Promotion:** The first eligible waiting-list participant is promoted when a confirmed registration is cancelled.
4. **Duplicate Prevention:** A student cannot register more than once for the same event.
5. **Past Event Restrictions:** Registration and cancellation are forbidden after an event starts.
6. **Capacity Reduction:** Event capacity cannot be reduced below the current number of confirmed participants.
7. **Cancelled Events:** Cancelled events disappear from public listings but remain visible in students' registration history.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.11, Django 5.2 |
| Database | PostgreSQL |
| Data Access | Django ORM |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Automated Testing | pytest, pytest-django |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Continuous Integration | GitHub Actions |
| Android Application | Capacitor (planned) |

## Architecture

The application follows an MVC-oriented architecture enhanced with a dedicated **Service Layer**.

The main architectural principles are:

- Separation of presentation, business logic, and data access.
- Centralized implementation of business rules in the Service Layer.
- Server-side role-based authorization.
- Database integrity and transactional consistency.
- Automated verification of critical application behavior.

PostgreSQL transactions and appropriate row-level locking will be used to protect capacity-sensitive operations against concurrent registration requests.

## Getting Started

The application is currently in its initial development phase. Installation and execution instructions will be added once the application structure and runtime configuration are implemented and verified.

## Quality Assurance

Testing is an essential part of the development process.

The planned test coverage includes:

- All seven business rules.
- Authentication and authorization.
- Role-specific access restrictions.
- Event ownership and management.
- Duplicate registration prevention.
- Waiting-list ordering and automatic promotion.
- Concurrent registration and capacity enforcement.

GitHub Actions will be configured to run automated tests on repository updates.

## AI-Assisted Development

AI-assisted development tools are used to support requirements analysis, architecture planning, implementation, code review, debugging, and documentation.

AI-generated code is reviewed and verified through engineering practices and automated tests rather than being accepted without validation.

## Development Tools

The development workflow uses:

- Git and GitHub for version control.
- Docker for containerized development.
- Jenkins for CI/CD experimentation.
- AI-assisted coding tools for development support.

## Project Goals

Campus Events aims to deliver a reliable, maintainable, and user-friendly university event management system, while demonstrating sound software engineering principles and responsible AI-assisted development.

---

**Campus Events — Discover. Register. Participate.**

