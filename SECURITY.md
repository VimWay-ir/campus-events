# Security Specification — Campus Events

## 1. Purpose

This document defines the security requirements, controls, and implementation guidelines for Campus Events.

The application handles user accounts, event information, registration records, and participant data. Security must therefore be considered throughout design, implementation, testing, and deployment.

The objective is to protect:

- User accounts and authentication credentials.
- Student registration and participation records.
- Organizer-owned events.
- Administrative operations.
- Application availability and data integrity.
- Confidential information and deployment secrets.

Security controls MUST be enforced on the server side. Client-side validation and interface restrictions are not security boundaries.

## 2. Security Principles

The application MUST follow these principles:

1. **Least Privilege:** Users receive only the permissions required by their application role.
2. **Deny by Default:** Access is denied unless explicitly authorized.
3. **Server-Side Enforcement:** All protected operations are validated on the server.
4. **Defense in Depth:** Security must not depend on a single control.
5. **Secure Defaults:** Production configuration must use secure settings by default.
6. **Input Validation:** All untrusted input must be validated.
7. **Data Minimization:** Users should access only the data necessary for their tasks.
8. **Secure Secret Management:** Credentials and secrets must never be committed to source control.
9. **Auditability:** Sensitive administrative operations should be traceable.
10. **Fail Securely:** Errors must not disclose sensitive internal information.

## 3. Authentication Security

Django's authentication framework MUST be used for password management, authentication, and session handling.

### 3.1 Password Security

- Passwords MUST be stored using Django's password-hashing mechanisms.
- Plain-text passwords MUST never be stored.
- Passwords MUST never appear in application logs.
- Password validation must use Django's configured password validators.
- Password reset functionality, if implemented, must use secure, time-limited tokens.
- Passwords and authentication tokens must never be included in URLs unnecessarily.

### 3.2 Login Protection

The application should:

- Use Django's authentication mechanisms.
- Return generic login failure messages that do not reveal whether an account exists.
- Apply reasonable rate limiting to repeated authentication attempts.
- Use secure session configuration in production.
- Avoid exposing authentication credentials in logs or error responses.

### 3.3 Session Security

Production configuration MUST include:

- HTTPS-only session cookies.
- HTTP-only session cookies.
- Appropriate `SameSite` cookie settings.
- Secure CSRF cookies.
- Session expiration policies.
- Session invalidation on logout.

The application must not expose session identifiers to client-side JavaScript.

## 4. Authorization and Role Security

Each application user MUST have exactly one application role:

- `STUDENT`
- `ORGANIZER`
- `ADMIN`

Role-based authorization must be enforced on every protected server-side operation.

### 4.1 Student Permissions

Students may:

- Browse public active events.
- View public event information.
- Register for eligible events.
- Cancel their own eligible registrations.
- View their own registration history.

Students MUST NOT:

- Create or modify events.
- Change event capacity.
- Access private participant lists.
- View another student's private registration records.
- Grant roles.
- Access administrative operations.

### 4.2 Organizer Permissions

Organizers may:

- Create events.
- Modify events they own.
- Cancel events they own.
- View participant lists for their own events.
- View confirmed participants and ordered waitlists.

Organizers MUST NOT:

- Modify another organizer's events.
- Cancel another organizer's events.
- Access unrelated private participant information.
- Grant administrative roles.
- Perform admin-only operations.

Ownership MUST be checked against the authenticated user and the persisted event record.

The application MUST NOT trust an event owner ID submitted by the browser.

### 4.3 Admin Permissions

Admins may:

- Access the application administration panel.
- View and manage user accounts.
- Grant Organizer roles according to the application's authorization policy.
- Perform explicitly authorized administrative operations.

Administrative permissions must be implemented explicitly and tested.

### 4.4 Role Escalation Prevention

Users MUST NOT be able to change their own role through:

- Signup forms.
- Profile update forms.
- Query parameters.
- Request bodies.
- Manipulated HTTP requests.
- Client-side JavaScript.

The role field must not be freely editable through ordinary user-facing forms.

Role changes must occur through an authorized administrative service.

Django's `is_staff` and `is_superuser` flags must be handled separately from the application's role field.

## 5. Object-Level Access Control

Every operation involving a specific event or registration must verify that the authenticated user is authorized to access or modify that object.

Examples:

- An organizer can modify only their own events.
- A student can cancel only their own registration.
- An organizer can view participant lists only for events they own.
- A student cannot retrieve another student's private registration information by changing an ID in a URL.

The application must avoid Insecure Direct Object Reference (IDOR) vulnerabilities.

Authorization must be checked on the server even if the interface hides unauthorized actions.

## 6. Input Validation and Injection Protection

All user-controlled input must be treated as untrusted.

### 6.1 Input Validation

Validate:

- Event titles and descriptions.
- Event categories.
- Start and end dates.
- Event capacity.
- Venue information.
- User registration data.
- Search and filter parameters.
- Identifiers used in application operations.

Validation must occur at the appropriate form, service, and database levels.

### 6.2 SQL Injection

- Use Django ORM for normal database access.
- Avoid constructing SQL queries through string concatenation.
- Use parameterized queries when raw SQL is genuinely necessary.
- Review any raw database query carefully.

### 6.3 Cross-Site Scripting (XSS)

- Use Django template auto-escaping.
- Avoid marking user-generated content as safe without rigorous sanitization.
- Do not insert untrusted data into JavaScript or HTML contexts without appropriate encoding.
- Treat event descriptions and user-generated text as potentially malicious.

### 6.4 Cross-Site Request Forgery (CSRF)

- Keep Django CSRF middleware enabled.
- Include CSRF tokens in state-changing HTML forms.
- Do not exempt sensitive operations from CSRF protection without a documented security justification.
- Use appropriate CSRF configuration for any future API endpoints.

### 6.5 File Upload Security

If file uploads are introduced:

- Restrict allowed file types.
- Validate actual file content rather than trusting extensions.
- Enforce file-size limits.
- Generate safe storage names.
- Prevent uploaded files from being executed.
- Store files outside executable application paths where appropriate.

File uploads are not required for the initial implementation and should not be introduced without a clear product requirement.

## 7. Database Integrity and Transaction Security

The database is a critical security and correctness boundary.

The implementation MUST:

- Use a dedicated database account with only required permissions.
- Avoid exposing database credentials.
- Use Django ORM and parameterized database operations.
- Apply database constraints for critical invariants.
- Use transactions for multi-step state changes.
- Lock capacity-sensitive event records using PostgreSQL row-level locking.
- Validate ownership and business permissions before modifying records.

The following invariants must be preserved:

- Confirmed registrations never exceed event capacity.
- A student cannot have multiple active registrations for the same event.
- A cancelled event cannot accept new registrations.
- Unauthorized users cannot modify protected records.
- Historical registration records must not be silently deleted during event cancellation.

Security controls must not weaken the R1–R7 business rules.

## 8. Sensitive Data Protection

The application should collect and expose only the information required for its functionality.

Examples:

- Students can access their own registration history.
- Organizers can access participant information only for their own events.
- Public event pages must not expose private registration data.
- Password hashes and authentication secrets must never be returned in application responses.
- Administrative data must be protected by explicit authorization.

Sensitive information must not be included in debug messages or ordinary application logs.

The initial application should avoid collecting unnecessary personal information.

## 9. Security Headers and HTTPS

Production deployment MUST use HTTPS.

Production security configuration should include:

- `SECURE_SSL_REDIRECT`
- `SESSION_COOKIE_SECURE`
- `CSRF_COOKIE_SECURE`
- `SECURE_CONTENT_TYPE_NOSNIFF`
- Appropriate `X_FRAME_OPTIONS`
- A suitable Content Security Policy where practical
- HSTS after HTTPS deployment has been correctly verified

HSTS must not be enabled prematurely in an environment where HTTPS is not correctly configured.

Trusted host configuration must use an explicit production `ALLOWED_HOSTS` list.

## 10. Secrets and Environment Configuration

The following information MUST NOT be committed to Git:

- Django `SECRET_KEY`.
- Database passwords.
- API keys.
- Email credentials.
- Production access tokens.
- Private deployment credentials.

The project must:

- Read secrets from environment variables.
- Provide `.env.example` with variable names and safe placeholders.
- Exclude `.env` from `.gitignore`.
- Use secure secret storage in the deployment environment.
- Rotate any credential accidentally exposed in repository history.

The Django development configuration MUST NOT be used as production configuration.

## 11. Error Handling and Logging

The application must not expose:

- Python tracebacks to ordinary users.
- Database connection strings.
- Secret keys.
- Passwords.
- Session identifiers.
- Internal infrastructure details.

Production configuration MUST disable Django debug mode.

Logging should capture security-relevant events, such as:

- Authentication failures.
- Unauthorized access attempts.
- Role changes.
- Event ownership violations.
- Sensitive administrative operations.
- Unexpected application errors.

Logs must avoid recording passwords, tokens, and unnecessary personal information.

Administrative actions should include sufficient context to support investigation, without storing sensitive credentials.

## 12. Abuse Prevention and Rate Limiting

The application should apply reasonable request limits to operations that may be abused.

Priority operations include:

- Login attempts.
- Account registration.
- Password reset requests, if implemented.
- Repeated event registration attempts.
- Search endpoints that may generate excessive database load.

Rate limits should be configured according to deployment capabilities.

Rate limiting must not replace authentication, authorization, or business-rule validation.

## 13. Dependency and Supply-Chain Security

Third-party packages introduce security and maintenance risks.

The project MUST:

- Pin or otherwise control dependency versions.
- Avoid unnecessary dependencies.
- Review package sources and maintenance status.
- Update vulnerable dependencies.
- Use automated dependency security checks where practical.
- Review AI-generated dependency recommendations before installation.

Dependency changes must be tested before being accepted.

## 14. AI-Assisted Development Security Review

AI-generated code must be reviewed before integration.

The review must pay particular attention to:

- Authentication and password handling.
- Role-based authorization.
- Organizer ownership checks.
- SQL and template injection risks.
- CSRF protection.
- Secret exposure.
- Unsafe file handling.
- Transaction boundaries.
- Concurrency and race conditions.
- Insecure dependency recommendations.

AI-generated code MUST NOT be considered secure merely because it compiles or passes basic functional tests.

Security-related changes should include relevant automated tests and be recorded in `PROMPTS.md` where AI assistance was used.

## 15. Security Testing Matrix

| Test ID | Security Scenario | Expected Result |
|---|---|---|
| SEC-T01 | Student attempts to create an event | Access denied |
| SEC-T02 | Organizer modifies another organizer's event | Access denied |
| SEC-T03 | Student changes registration ID to access another student's record | Access denied |
| SEC-T04 | User submits ADMIN role during signup | Role escalation prevented |
| SEC-T05 | Unauthenticated user accesses a protected operation | Access denied or redirected |
| SEC-T06 | User submits a state-changing request without a valid CSRF token | Request rejected |
| SEC-T07 | Malicious event text is rendered | Output safely escaped |
| SEC-T08 | Invalid input is submitted to a service | Operation rejected |
| SEC-T09 | Production configuration exposes debug information | Debug mode must be disabled |
| SEC-T10 | Repository is checked for committed secrets | No active secrets are present |
| SEC-T11 | Non-admin attempts to grant Organizer role | Access denied |
| SEC-T12 | Student requests private participant information | Access denied |
| SEC-T13 | Organizer accesses another organizer's participant list | Access denied |
| SEC-T14 | User attempts to modify protected data through direct HTTP requests | Server-side authorization remains effective |

These tests supplement the authentication and role-based authorization tests in `TESTING_STRATEGY.md`.

## 16. Security Review Checklist

Before deployment, verify:

- [ ] Production debug mode is disabled.
- [ ] HTTPS is configured.
- [ ] Secret keys are not committed.
- [ ] Database credentials are stored securely.
- [ ] Allowed hosts are explicitly configured.
- [ ] CSRF middleware is enabled.
- [ ] Session cookies use secure settings.
- [ ] Passwords use Django's password hashing.
- [ ] Role escalation is prevented.
- [ ] Organizer ownership is checked server-side.
- [ ] Student data is protected against unauthorized access.
- [ ] Templates safely escape user-generated content.
- [ ] Database operations use safe query mechanisms.
- [ ] Sensitive operations use appropriate transactions.
- [ ] Security tests pass.
- [ ] Dependencies have been reviewed.
- [ ] Error responses do not expose internal details.

## 17. Incident and Vulnerability Handling

If a security vulnerability is discovered:

1. Record the affected component and the observed behavior.
2. Assess the impact and whether sensitive data may have been exposed.
3. Prioritize remediation based on severity.
4. Fix the underlying cause rather than only hiding the visible symptom.
5. Add a regression test.
6. Review related components for the same vulnerability.
7. Rotate exposed credentials when necessary.
8. Document the resolution without publishing secrets or sensitive user data.

## 18. Definition of Security Completion

Security implementation is considered complete only when:

- Authentication is implemented using secure framework mechanisms.
- Role-based authorization is enforced server-side.
- Object ownership checks are verified.
- Role escalation is prevented.
- CSRF and XSS protections are correctly configured.
- Database operations preserve integrity.
- Production secrets are managed securely.
- Debug information is not exposed in production.
- Security tests pass.
- Deployment configuration has been reviewed.

**Document status:** Security specification  
**Implementation status:** Not yet verified