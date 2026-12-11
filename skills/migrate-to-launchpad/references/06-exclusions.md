# Exclusions: authentication, API exposure, infrastructure

> **Read this file when:** phase 2 when tagging S-EXC items, and phase 5 when writing app/99.

## 8.6 Exclusions (references/06)

| Category | Examples in the source | Handling |
|---|---|---|
| Authentication | Login and logout, sign-up, password reset, sessions, JWT or token handling, identity providers, MFA, end-user API keys | EXC item with evidence. Launchpad provides authentication (Launchpad IDM, OIDC or SAML for subscribers). |
| Authorization rules | Role checks, ownership rules, menu visibility by role | Keep. Personas and access rights in blueprint.md; fine-grained rules as ACC- items. |
| API exposure | Routers and controllers, the app's own OpenAPI spec, API gateway, CORS, rate limits, versioning | EXC item. Launchpad exposes DX APIs automatically. Use endpoints only as analysis input. If external systems call the app today, note in app/99 that they will use the DX API and list the payload-to-case-field mapping. |
| Infrastructure | Database engines, ORM, migrations, caches, message brokers, containers, CI/CD, logging, scaling | EXC item. Case Types and Data Types imply persistence. |
| Front-end plumbing | State management, router, API client, build tooling, CSS framework | EXC item. Screens are mapped to Views. |
| Multi-tenancy plumbing | `tenant_id` filters, tenant middleware | EXC item. Use Launchpad subscribers; per-tenant settings become Configuration Settings. |
| Secrets | Keys, passwords, connection strings | Never copied. Refer to them by name in Authentication Profiles or Configuration Settings. |
| Technical plumbing in code | Database sessions, HTTP clients, loggers, retry counters, caches, locks, request and response objects (references/09 §9.2 rule 10) | One EXC item per category, not per variable. |
