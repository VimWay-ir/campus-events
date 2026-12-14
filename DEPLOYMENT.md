# Deployment Specification — Campus Events

## 1. Purpose

This document defines the deployment strategy for Campus Events, covering local development, containerized execution, production configuration, database management, continuous integration, and public availability.

The deployment process must be reproducible, secure, and sufficiently documented for the course instructor to evaluate the application.

The project has two deployment environments:

- Development: Local development and testing.
- Production: Publicly accessible application for evaluation.

## 2. Deployment Objectives

The deployment MUST satisfy the following objectives:

1. The application runs locally using documented instructions.
2. PostgreSQL is used as the intended production database.
3. Configuration and secrets are supplied through environment variables.
4. Production debug mode is disabled.
5. The deployed application is accessible through HTTPS.
6. Sample data is available for evaluation.
7. Student, Organizer, and Admin test accounts are provided.
8. Database migrations can be applied reproducibly.
9. Automated tests run through GitHub Actions.
10. The instructor can access the deployed application without needing the development environment.

## 3. Technology Stack

| Component | Selected Technology |
|---|---|
| Programming language | Python 3.11 |
| Web framework | Django 5.2 |
| Database | PostgreSQL |
| ORM | Django ORM |
| Web server | Production-ready WSGI server |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Containerization | Docker |
| Local orchestration | Docker Compose |
| Automated testing | pytest and pytest-django |
| CI/CD | GitHub Actions |
| Source control | Git and GitHub |

Exact dependency versions and deployment-specific configuration must be maintained in the project configuration files.

## 4. Development Environment

### 4.1 Local Requirements

The development environment requires:

- Windows 11 or another supported operating system.
- Python 3.11.
- Git.
- Docker Desktop.
- Docker Compose.
- A code editor such as VS Code or Windsurf.

### 4.2 Local Configuration

The project must provide:

- `.env.example`
- `.gitignore`
- `Dockerfile`
- `compose.yaml`
- Django development settings.

A developer must be able to create a local `.env` file from the example configuration without exposing secrets in Git.

### 4.3 Local Execution

The final README must provide verified commands for:

1. Cloning the repository.
2. Creating the environment file.
3. Starting PostgreSQL.
4. Installing dependencies.
5. Applying migrations.
6. Creating an administrator account.
7. Loading sample data.
8. Running the Django development server.
9. Running automated tests.

Commands must be tested before being documented as verified.

## 5. Docker Architecture

Docker will provide a reproducible development environment.

The initial Docker Compose architecture should include:

- `web`: Django application.
- `db`: PostgreSQL database.

An optional database administration interface may be added for development only.

### 5.1 Container Requirements

Containers should:

- Use appropriate base images.
- Avoid unnecessary packages.
- Read configuration from environment variables.
- Expose only required ports.
- Use persistent storage for PostgreSQL.
- Support reproducible startup.
- Avoid embedding secrets in image layers.

### 5.2 Database Persistence

PostgreSQL data must be stored in a Docker volume.

Removing or rebuilding the application container must not accidentally delete the database volume.

Database reset operations must be explicit and documented.

## 6. Production Architecture

The production architecture consists of:

    Browser
       |
       | HTTPS
       v
    Application Hosting
       |
       v
    Django Application
       |
       v
    PostgreSQL Database

    Supporting Services:
    Static Asset Hosting
    Environment / Secret Configuration
    Logging and Monitoring

The production application must use a production-ready application server rather than Django's development server.

Static assets must be collected and served through an appropriate production configuration.

## 7. Hosting Strategy

The hosting provider will be selected after verifying:

- Availability from the developer's network.
- Free-tier eligibility and limitations.
- PostgreSQL compatibility.
- Persistent database storage.
- Deployment support for Django.
- Environment-variable configuration.
- HTTPS support.
- Application availability for instructor evaluation.

Render and compatible managed PostgreSQL providers are candidate options, not guaranteed free or permanently available services.

The final provider and its configuration must be recorded here after successful deployment.

## 8. Environment Variables

Production configuration must use environment variables.

Expected variable names include:

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` | Debug mode |
| `DJANGO_ALLOWED_HOSTS` | Allowed hostnames |
| `DATABASE_URL` | Database connection |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Trusted CSRF origins |
| `DJANGO_SETTINGS_MODULE` | Settings module |
| `DJANGO_SECURE_SSL_REDIRECT` | HTTPS redirect configuration |

The exact implementation may use additional variables.

Rules:

- `.env` MUST be excluded from Git.
- `.env.example` MUST contain safe placeholders.
- Production secrets MUST be configured through the hosting provider's secret-management interface.
- Production credentials MUST NOT be written into source code.
- Any exposed credential must be rotated.

## 9. Database Migration Strategy

Database schema changes must be managed through Django migrations.

The deployment process must:

1. Install the correct application dependencies.
2. Connect to the configured PostgreSQL database.
3. Apply pending migrations.
4. Verify the resulting application state.
5. Avoid destructive database operations during routine deployment.

Migrations must be committed to Git.

Production database migrations must be reviewed before execution.

## 10. Static and Media Files

Static files include:

- CSS.
- JavaScript.
- Images.
- Frontend assets.

Django's `collectstatic` command must be included in the production deployment process.

Static files should be served using an appropriate production mechanism, such as WhiteNoise or a dedicated static-file service.

If user-uploaded media is introduced, it must use persistent storage appropriate to the hosting environment.

Uploaded files must not rely on temporary application-container storage.

## 11. Sample Data and Evaluation Accounts

The deployed application must contain realistic sample data.

Required sample accounts:

- Student.
- Organizer.
- Admin.

The README must explain how the instructor can access each role.

Rules:

- Sample accounts must use non-sensitive test credentials.
- Test credentials must never be reused for real accounts.
- Public test accounts must not contain real personal information.
- Admin access must be protected against unintended public use.
- Seed data must be reproducible.
- Loading seed data must not create uncontrolled duplicate records.

The actual test credentials will be documented after the application is implemented and deployed.

## 12. Deployment Process

The production deployment process should follow these stages:

1. Review the source code.
2. Run local automated tests.
3. Verify GitHub Actions.
4. Configure production environment variables.
5. Provision PostgreSQL.
6. Configure the application hosting service.
7. Build and deploy the application.
8. Apply database migrations.
9. Load sample data.
10. Create or verify evaluation accounts.
11. Verify HTTPS.
12. Run production smoke tests.
13. Record the public application URL.

A deployment is not complete merely because the hosting provider reports a successful build.

The deployed application must be tested through its public URL.

## 13. Production Smoke Tests

After deployment, verify:

| Test ID | Scenario | Expected Result |
|---|---|---|
| DEP-T01 | Open public application URL | Application loads |
| DEP-T02 | Open login page | Login page works |
| DEP-T03 | Login as Student | Student dashboard loads |
| DEP-T04 | Login as Organizer | Organizer dashboard loads |
| DEP-T05 | Login as Admin | Admin functionality is available |
| DEP-T06 | Browse events | Active events are displayed |
| DEP-T07 | Register for an event | Registration works |
| DEP-T08 | Cancel a registration | Cancellation works |
| DEP-T09 | Open application over HTTP | Redirects to HTTPS where configured |
| DEP-T10 | Restart application instance | Application reconnects to persistent database |
| DEP-T11 | Access protected operation without authorization | Access is denied |
| DEP-T12 | Verify event history | Historical records remain available |

## 14. Continuous Integration and Deployment

GitHub Actions is mandatory for automated testing.

The CI workflow must run on every push and pull request.

It should:

- Set up Python 3.11.
- Start PostgreSQL.
- Install dependencies.
- Apply migrations.
- Execute automated tests.
- Report the result.

Automatic production deployment may be enabled after the CI workflow is reliable.

Deployment must not proceed when required tests fail, where the hosting integration supports this restriction.

## 15. Database Backup and Recovery

Production database data must be treated as persistent application data.

The selected hosting provider's backup and recovery capabilities must be reviewed.

The deployment documentation must record:

- Backup availability.
- Backup retention policy.
- Recovery procedure.
- Database export procedure.
- Any free-tier backup limitations.

A successful deployment must not be interpreted as proof that backup and recovery are configured.

## 16. Monitoring and Operational Reliability

The production application should provide:

- Application error logging.
- Database connection error visibility.
- Deployment logs.
- Health-check endpoint where appropriate.
- Basic availability verification.

Logs must not contain passwords, session tokens, secret keys, or unnecessary personal information.

The application should fail safely when the database is unavailable.

## 17. Deployment Security Checklist

Before production release:

- [ ] `DEBUG` is disabled.
- [ ] HTTPS is configured.
- [ ] Allowed hosts are explicitly configured.
- [ ] CSRF trusted origins are configured correctly.
- [ ] Secret keys are stored securely.
- [ ] Database credentials are not committed.
- [ ] Database migrations are applied.
- [ ] Static files are served correctly.
- [ ] PostgreSQL persistence is verified.
- [ ] Test accounts are configured.
- [ ] Administrative access is protected.
- [ ] Production error pages do not expose tracebacks.
- [ ] Application dependencies have been reviewed.

## 18. Deployment Evidence

The final submission must include:

- GitHub repository URL.
- Public application URL.
- Successful GitHub Actions workflow.
- Documented local execution instructions.
- Evaluation accounts for all required roles.
- Evidence that the deployed application was tested.

If public deployment becomes technically unavailable, a documented local execution procedure and an instructor-accessible execution video should be prepared as a fallback, subject to the assignment's submission requirements.

## 19. Deployment Completion Criteria

Deployment is considered complete only when:

- The application runs locally using documented instructions.
- PostgreSQL is configured.
- Production secrets are managed securely.
- The public application URL is accessible.
- HTTPS works.
- Sample data is available.
- Student, Organizer, and Admin accounts work.
- Core workflows pass production smoke tests.
- GitHub Actions runs successfully.
- The README contains accurate deployment instructions.

**Document status:** Deployment specification  
**Implementation status:** Not yet verified