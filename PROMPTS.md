# AI-Assisted Development Log — Campus Events

## 1. Purpose

This document records the use of AI-assisted development tools throughout the Campus Events project.

It provides transparency about:

- The objectives of AI-assisted tasks.
- The prompts and instructions used.
- The generated or modified artifacts.
- Human review and engineering decisions.
- Corrections made during development.
- Verification methods and results.

AI tools are used as development assistants. They do not replace engineering judgment, requirements analysis, testing, security review, or responsibility for the final software.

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
| GitHub | Source control, change history, and collaboration |
| GitHub Actions | Automated verification of the repository |

Only tools actually used during the project should be retained in the final tool list. Their use must be distinguished from tools merely considered or planned.

## 4. Prompt and Decision Log

The following entries summarize the key AI-assisted activities in chronological order. They are descriptions of the work performed, not claims that every sentence is an exact verbatim prompt.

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

**Verification status:** Requirements must be checked against the original assignment before final submission.

### P-002 — README Design

**Objective:** Create a concise and professional GitHub project overview.

**Prompt summary:**

Design a high-quality README for Campus Events using professional open-source project documentation practices. Include project purpose, core features, technology stack, architecture overview, setup guidance, and project status without unnecessary repetition.

**AI-assisted output:**

- `README.md`

**Human review:**

The README structure and content were refined to balance completeness and readability.

**Verification status:** Repository presence and rendered Markdown can be checked on GitHub. Setup instructions must be verified against the final implementation.

### P-003 — AI Coding Instructions

**Objective:** Define engineering rules for AI coding agents.

**Prompt summary:**

Create root-level AI development instructions that define the project architecture, layer responsibilities, business-rule ownership, database-access restrictions, testing expectations, security requirements, and coding standards.

**AI-assisted output:**

- `AGENTS.md`

**Human review:**

The instructions establish service-layer ownership of R1–R7 and prohibit business workflows in views and templates.

**Verification status:** Must be checked against the actual source code during implementation.

### P-004 — Software Requirements Specification

**Objective:** Transform assignment requirements into a structured software specification.

**Prompt summary:**

Produce a Software Requirements Specification for Campus Events, including actors, functional requirements, non-functional requirements, business rules, acceptance expectations, and scope boundaries.

**AI-assisted output:**

- `SRS.md`

**Human review:**

The specification includes the required roles, authentication, event management, registration, waitlist, participant lists, and bilingual interface requirements.

**Verification status:** Must be reconciled with the instructor's specification and implemented functionality.

### P-005 — Business Rules Formalization

**Objective:** Define the seven mandatory business rules precisely.

**Prompt summary:**

Formalize R1–R7 with preconditions, expected behavior, invariants, edge cases, transaction requirements, and test scenarios. Identify concurrency risks in registration and cancellation operations.

**AI-assisted output:**

- `BUSINESS_RULES.md`

**Human review:**

The rules were separated into explicit behaviors to support implementation and automated verification.

**Verification status:** Business-rule correctness must be demonstrated through service implementation and automated tests.

### P-006 — Acceptance Criteria

**Objective:** Define measurable conditions for feature acceptance.

**Prompt summary:**

Convert the project requirements and business rules into uniquely identified acceptance criteria. Include normal cases, invalid cases, authorization failures, concurrency conditions, and deployment expectations.

**AI-assisted output:**

- `ACCEPTANCE_CRITERIA.md`

**Human review:**

Acceptance criteria were organized to support implementation review and testing.

**Verification status:** Each criterion must be linked to implementation and actual test evidence.

### P-007 — Requirements Traceability

**Objective:** Establish traceability from assignment requirements to implementation and tests.

**Prompt summary:**

Create a requirements traceability matrix connecting instructor requirements, SRS identifiers, business rules, architectural components, acceptance criteria, and planned automated tests. Do not mark unimplemented items as verified.

**AI-assisted output:**

- `TRACEABILITY_MATRIX.md`

**Human review:**

Implementation and verification status were explicitly distinguished.

**Verification status:** The matrix must be updated as real source files and test results become available.

### P-008 — Architecture Design

**Objective:** Define the application architecture before implementation.

**Prompt summary:**

Design a modular Django architecture with clear separation between presentation, services, selectors, models, and infrastructure. Define domain entities, authorization boundaries, transaction handling, concurrency control, and the project structure.

**AI-assisted output:**

- `ARCHITECTURE.md`

**Human review:**

The design uses a modular monolith, PostgreSQL, a custom Django User model, and event-level locking for capacity-sensitive operations.

A key domain distinction was established: event cancellation is separate from student registration cancellation. Historical registration records must remain available.

**Verification status:** Architecture decisions are specifications until confirmed by implementation and tests.

### P-009 — Testing Strategy

**Objective:** Plan comprehensive automated testing.

**Prompt summary:**

Develop a testing strategy covering R1–R7, authentication, role-based authorization, organizer ownership, selectors, integration workflows, PostgreSQL concurrency, and GitHub Actions.

**AI-assisted output:**

- `TESTING_STRATEGY.md`

**Human review:**

SQLite was distinguished from PostgreSQL for concurrency verification. The strategy requires database-backed tests for row-level locking behavior.

**Verification status:** No test is considered passed until it has actually executed successfully.

### P-010 — Security Specification

**Objective:** Define security controls and security test scenarios.

**Prompt summary:**

Prepare a security specification covering authentication, authorization, role escalation, object-level access, input validation, SQL injection, XSS, CSRF, secrets, secure deployment, logging, and security testing.

**AI-assisted output:**

- `SECURITY.md`

**Human review:**

The specification emphasizes server-side authorization, organizer ownership validation, and separation of application roles from Django administrative flags.

**Verification status:** Security controls require implementation review and automated verification.

### P-011 — Deployment Strategy

**Objective:** Define reproducible local and production deployment procedures.

**Prompt summary:**

Design a deployment strategy for a Django and PostgreSQL application using Docker Compose locally and a suitable hosting provider in production. Include environment variables, migrations, static files, sample accounts, CI, smoke tests, and deployment security.

**AI-assisted output:**

- `DEPLOYMENT.md`

**Human review:**

Hosting providers are treated as candidates until their availability, database persistence, and deployment behavior are verified.

**Verification status:** Deployment remains unverified until the application is publicly accessible and its workflows have been tested.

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

## 6. Known Areas Requiring Implementation Verification

The following design decisions require explicit verification during development:

| Area | Required Verification |
|---|---|
| Custom User model | Configured before the first migration |
| Application roles | Exactly one role per user |
| Duplicate prevention | Database constraint for active registrations |
| Capacity management | PostgreSQL transaction and row locking |
| Waitlist ordering | Deterministic ordering |
| Automatic promotion | Atomic cancellation and promotion |
| Event cancellation | Historical registration records preserved |
| Organizer ownership | Server-side ownership enforcement |
| Security | Automated authorization and security tests |
| Internationalization | Persian RTL and English LTR |
| CI | Successful GitHub Actions execution |
| Deployment | Public application and production smoke tests |

## 7. Recording Future AI-Assisted Changes

Future significant AI-assisted development tasks should be appended to this document.

Each new entry should contain:

- Prompt ID.
- Date.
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

At the time of this documentation stage:

- Project requirements have been analyzed.
- Core engineering specifications have been prepared.
- Architecture and testing strategies have been documented.
- Security and deployment specifications have been prepared.
- Actual application implementation and automated test execution remain separate tasks.

The presence of a design document does not imply that its corresponding functionality has been implemented.

## 9. AI Use Disclosure

Campus Events is an AI-assisted software engineering project.

AI tools have supported requirements analysis, documentation, architecture planning, and development guidance.

All AI-assisted implementation contributions must be reviewed, tested, and accepted by the project developer before being considered part of the final application.

The project developer remains responsible for the correctness, security, maintainability, and final quality of the submitted software.

---

**Document status:** AI-assisted development log  
**Implementation status:** Documentation stage completed; implementation verification pending