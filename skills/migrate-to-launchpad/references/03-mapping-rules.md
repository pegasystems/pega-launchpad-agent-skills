# Mapping rules: structure, fields and logic

> **Read this file when:** phase 3, for every S-ENT, S-WF, S-ACT, S-RULE, S-JOB, S-NTF, S-ROLE and S-CFG item, and in phase 4 for field types. Read references/08 before deciding S-ENT or S-REL items. For code inside functions (arguments, locals, loops, error handling, library calls), use references/09.

## 8.1 Structure → Blueprint (references/03)

| Source signal | Blueprint element | Guidance |
|---|---|---|
| Entity with a status or lifecycle, assignees, approvals, due dates or audit needs | Case Type | Singular business noun, for example "Expense Report" |
| Status enum or state machine | Stages (business milestones), alternate stages, resolution statuses | Group statuses into a few milestones (as a rule of thumb, 3–7 primary stages). Negative end states (rejected, cancelled, withdrawn) become alternate stages. |
| Ordered actions within a status (endpoint sequences, wizard pages, pipeline steps) | Processes and steps | One step is one unit of work by one actor |
| Create form or create endpoint | Create stage and case creation fields | Only the fields needed to start the case |
| Approve or reject actions, review screens, maker-checker | Approval step, plus an alternate stage for rejection | |
| Server-side processing within the flow | Automated step | Logic detail goes to app/05 and app/08 |
| LLM call within the flow | AI-powered step or Agent step | Detail goes to app/06 and app/07 |
| Branching ("if amount > limit, manual review") | Decision in the process | The exact condition goes to app/05 |
| Child records with their own lifecycle or owner | Child Case Type (case hierarchy) | |
| Uploaded documents of known types | Attachment categories | |
| Master or reference data with create/read/update/delete and no workflow | Data Object (Launchpad Data Type) | System of record is Launchpad or the external system |
| Child rows owned by one parent, with no lifecycle | Embedded Data (list) | Only if never shared, searched or reported on their own (references/08-data-relationships.md §8.7) |
| Foreign key to master data | Reference field (single or list) | On the entity that holds the key; Launchpad adds the reverse field (references/08-data-relationships.md §8.7) |
| Enumerations and lookups | Picklist values | |
| Roles, permission groups, actor types | Personas with access rights and channels | |
| External systems that are read or written | Integrations (system of record) | Not LLM providers |
| Customer-facing web, chat, mobile, email intake | Persona channels | |
| Reports and dashboards | Reports and insights, described in business terms | |

## 8.2 Field type mapping (references/03)

Confirm exact type names in the Launchpad Studio field picker. The list below follows the field-configuration topics in the Launchpad documentation.

| Source | Launchpad field type | Notes |
|---|---|---|
| Short string | Text | |
| Long text | Text (paragraph) | |
| Integer | Integer | |
| Float or decimal | Decimal | |
| Money (amount, price, `*_cents`) | Currency | Convert minor units to major units |
| Ratio or percent | Percentage | |
| Boolean | Boolean | |
| Date | Date | |
| Datetime or timestamp | Date Time | |
| Enum | Picklist | List the values |
| List of plain values (tags, string arrays) | Embedded Data (list) with one Text field, or one Text field with a value per line | Launchpad has no list of scalar values (references/09 §9.2) |
| Email, phone, URL | Email, Phone, URL | All three are Blueprint field types |
| File, blob or storage key | Attachment | Plus an attachment category |
| Coordinates or geographic address | Location | |
| Foreign key (single) | Reference (single record) to a Data Type or Case Type | Decide with references/08-data-relationships.md §8.7 |
| Foreign key to the users table (assignee, reviewer, owner) | User Reference in Blueprint (verify what the import creates in Launchpad) | `created_by` is not modelled; routing goes to app/08 |
| Owned one-to-one (a value object such as an address) | Embedded Data (single record) | |
| Owned one-to-many | Embedded Data (list), or a child Case if the rows have their own lifecycle | references/08-data-relationships.md §8.7 |
| Many-to-many join table | Reference (list). When the join row has its own fields: an Embedded Data list with a Reference in each row, or an association Data Type | references/08-data-relationships.md §8.7, app/02 |
| Self-referencing key (parent category, manager) | Reference to the same Data Type | A tree display is not built in; raise a Q- item if needed |
| JSON with a known shape | Embedded Data with defined fields | One level deep in blueprint.md; deeper levels go to app/02. Include a sample JSON; Launchpad can generate a data model from a JSON sample |
| Computed property | Calculated field | app/02 |
| Technical id or UUID | Not modelled | Unless it is a business key, in which case use a business key field |
| `created_at`, `updated_at`, `created_by`, `updated_by` | Not modelled: use the platform fields `CreateDateTime`, `UpdateDateTime`, `CreateUser` / `CreateUserID`, `UpdateUser` | The platform records audit data. Logic, Views and Insights reference these fields (§8.2.1) |
| Lifecycle status | Not a field | Use the Case stage and status (platform field `Status`) |
| Human-readable number or reference (claim number, order number) | Not a field | Case ID prefix; the platform field `BusinessID` holds it |
| Record title or label (`name`, `title`) on a Data Type or Case Type | The platform field `Name` when it is the record's display name; otherwise a new field with a distinct name | Never create a field named Name |
| Free-text `description` of the record | The platform field `Description`, when it is the record's general description | Otherwise give the new field a distinct name (for example "Incident Description"); never create a field named Description |
| Priority or urgency number used for work ordering | The platform field `Urgency` | A business priority with named values stays a Picklist field |
| `resolved_at`, `closed_at`, `closed_by`, `closure_reason` | Not modelled: `ResolvedTimestamp`, `ResolvedUser`, `ResolvedStatus`, `ReasonForStatusUpdate` | |
| `tenant_id`, `org_id` | Not modelled | Launchpad isolates subscribers; per-tenant settings become Configuration Settings |
| Password hashes, tokens, sessions | Dropped | Authentication is excluded |

### 8.2.1 Platform fields every object already has (reuse, never recreate)

Verified on a live tenant (2026-12-11). Every Case Type and Data Type inherits these. Never add a
field with one of these names: the import or an assistant would create a duplicate with a numeric
suffix (a field named "Description" becomes `Description2`), and logic would read the wrong one.
Record a source value mapped here as "Platform field" in the Variable register.

| Platform field | Namespace and class | Holds | Expression / View / Insight form |
|---|---|---|---|
| `ID` | PegaPlatform, Object | Internal key | `Primary.ID` (references, lookups) |
| `Name` | PegaPlatform, Object | Display name of the record | `Primary.Name` |
| `BusinessID` | PegaPlatform, BusinessObject | Case ID with prefix (for example VC-1001) | `Primary.BusinessID` |
| `Status` | PegaPlatform, BusinessObject | Case status (its value is the status **name**, references/12 §12.3) | `Primary.Status` |
| `Description` | PegaPlatform, BusinessObject | General description | `Primary.Description` |
| `Urgency` | PegaPlatform, BusinessObject | Work urgency | `Primary.Urgency` |
| `CurrentStageName`, `CurrentStageID` | PegaPlatform, BusinessObject | Current stage | |
| `ResolvedTimestamp`, `ResolvedUser`, `ResolvedStatus` | PegaPlatform, BusinessObject | Resolution audit | |
| `ReasonForStatusUpdate` | PegaPlatform, BusinessObject | Reason given with a status change | |
| `CreateDateTime`, `UpdateDateTime` | PegaPlatform, Auditable | Created / last updated | `Primary.CreateDateTime` |
| `CreateUser`, `UpdateUser` | PegaPlatform, Auditable | User references | Use for display and routing (Specific User) |
| `CreateUserID`, `UpdateUserID` | PegaPlatform, Auditable | User ID as text (deprecated, but the only scalar form) | Access Conditions need it (references/12 §12.3) |
| `Followers`, `AdHocAttachments`, `History`, `Assignments` | PegaPlatform, BusinessObject | Platform lists | Case widgets, not fields to model |

How app files use them: write the platform field's name in Build prompts ("the platform field
CreateDateTime", `Primary.CreateDateTime`), in rule JSON with `Namespace: "PegaPlatform"`, in Views
as `@P .PegaPlatform$$CreateDateTime`, and in Insights as `PegaPlatform__CreateDateTime`. Never write
"the case's create date" and leave the name to Studio. In `blueprint.md`, leave these out of the
data model; if a user must see one (for example "Submitted on"), say so in the screen card (app/09),
not as a new field.

## 8.3 Logic and behaviour → Launchpad rules (references/03)

| Source | Launchpad | App file |
|---|---|---|
| Field or format validation | Validation rules, field settings | 02 / 05 |
| Cross-field checks on submit | Validation (including outcome-specific validation for assignments) | 05 |
| Derived values | Calculated fields (backed by a Decision), Expressions | 02 / 05 |
| Business decisions (thresholds, eligibility, scoring tables) | Decisions (Table or Expression) | 05 |
| Conditions (visibility, gating, "is this allowed") | Boolean (Builder) Decisions named Is…/Has…/Can…. When rules are deprecated | 05 |
| Service methods that change data | Automations (arguments → Inputs, locals → Locals, return → Output; references/09) | 05 |
| Algorithms that rules cannot express | Custom Functions (code bundle), as a last resort | 05 |
| Assignment and routing logic | Routing, Work Queues, routing with Automation Expressions, Get Next Work | 08 |
| Due dates, reminders, escalations | SLA rules (case, stage, assignment) with escalation actions | 08 |
| Event-driven status changes | Case stage transitions; Event Triggers with Event Actions | 08 / 10 |
| Actions available at any time (withdraw, edit, add note) | Optional user actions, optional processes | 08 |
| Comments and notes | Pulse (built in) | 08 |
| Audit and history tables | Case history (built in), field history | 08 |
| Child workflows | Child case creation, parent/child synchronization | 08 |
| Emails, SMS, in-app notices | Notifications, Correspondences, automatic emails from cases | 10 |
| PDF or document generation | Document templates, PDF generation from case data | 10 |
| Cron and batch jobs | Schedulers (use SLAs for time-based case escalations) | 10 |
| Queue and event consumers | Event Triggers with Event Actions (Create Object only), Automations | 10 |
| Webhooks the app receives from other systems | Event Trigger, plus an Event Action that creates a case whose workflow does the work (Studio only) | 10 |
| Inbound email | Email listener that creates cases | 10 |
| Seed and fixture data | CSV import for Data Records (and cases where needed) | 02 |
| External API calls | Integration system, REST connector, Authentication Profile, JSON Transform, Data Page (read), create and update operations | 04 |
| OpenAPI file for an external system | Configure the integration system from the OpenAPI file | 04 |
| Common SaaS connector | Check Launchpad Boosters first | 04 |
| Role permissions | Access Roles per Persona | 03 |
| Row-level and ownership rules | Access Conditions, Access Policies (attribute-based access) | 03 |
| Per-tenant or per-customer settings, feature flags, tunable thresholds | Configuration Sets and Configuration Settings, read with `@AppSetting:Name()` | 03 |
| Secrets and API keys | Authentication Profiles (names only, never values) | 04 |
| Current user lookups (`current_user`, request user) | The platform's current-user Data Page (launchpad-design-patterns) | 05 |
