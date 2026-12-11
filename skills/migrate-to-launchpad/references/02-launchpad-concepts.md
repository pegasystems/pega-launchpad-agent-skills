# Launchpad and Blueprint concepts

> **Read this file when:** phase 3 (design) and whenever you name a Launchpad feature. Use only the concepts listed here; anything else becomes a Q- item or "verify in Launchpad Studio".

Last verified: 2026-12-10. These terms follow the Launchpad documentation's table of contents and the Launchpad agent skills (rule authoring guidance). Re-check after Launchpad releases and update this file.

## Concepts

- **Studio and process:** Launchpad Studio, Case Designer, UX tab, Rules Library. Branched development: build in branches and merge to main. AI Assistant for conversational authoring. Boosters (prebuilt components and integrations). Preview with sample data.
- **Blueprint:** application purpose, functional description, supporting assets. Data model fields: scalar types (Text, Boolean, Currency, DateTime, Date, Decimal, Email, Integer, Percentage, Phone, Time, URL), Attachment, User Reference, Embedded fields with their own sub-fields, and Case or Data references, each with Single or Multiple records; values captured as user input, calculated or picklist; a Primary flag. Case Types with stages and steps (human, automated, decision, AI-powered steps and AI Agents). Data Objects and integrations. Personas. Preview channels: occasional user, power user, web self-service, conversational self-service, DX API, MCP agent. Download the Blueprint file and import it into Launchpad Studio.
- **Case management:** Case Types; Create stage, primary stages, alternate stages; processes, subprocesses and decisions in processes. Steps: collect information, approval, automated steps, AI-populated case data. Case statuses and Case IDs. Case hierarchy: child case creation from parent cases, prefilled fields in child cases, and parent/child synchronization. Optional user actions and optional processes. Routing (Personas, Work Queues, Automation Expressions) and Get Next Work. SLAs for cases, stages, assignments and data records, with escalation actions. Pulse, case history and field history. Automatic emails, case event notifications, PDF generation, automatic attachment of files.
- **Data:** Data Model and fields (text, boolean, currency, date time, decimal, integer, percentage, location, picklist, phone, URL/image, attachment). Reference fields: single record or list of records, pointing to a Data Type or a Case Type; Launchpad adds a reverse Reference field to the referenced object. Embedded Data fields: single record or list of records, stored inside the owning Case or Data record; validation, pre- and post-processing for Embedded Data; a solo field from Embedded Data; Embedded Data in filters. Data relationships, including many-to-many relationships between objects, and dynamic referencing in Case Types and Data Types (check what it supports before relying on it). Primary fields, business key fields, calculated fields. Data model generated from a JSON sample. Classes. Data Types (which Blueprint calls Data Objects), Data Records, lifecycle on Data Types, User Actions on Data Types. Data Pages and the Operations tab. CSV import. Pega Platform's Query field type does not appear in the Launchpad documentation.
- **Access:** Personas, Access Groups, Access Roles, Work Queues. Attribute-based access with Access Conditions and Access Policies.
- **Integrations:** Authentication Profiles (Basic, OAuth 2.0, AWS Signature). Integration systems, REST connectors and OpenAPI-based configuration. Data connections, queries, JSON Transforms. Data Pages for reading external records; creating and updating records in external systems. Outbound email (SMTP or Microsoft Graph). Email listener that creates cases.
- **Rules:** Action Rules, Automations, Configuration Sets and Settings, Correspondences, Decisions (Expression, Table and Builder; Builder Decisions return a Boolean), Document templates, Event Triggers, Event Actions, Functions (built-in, and custom code bundles), Notifications, Schedulers, SLA Rules, Stage Rules, Validations, Format Rules, Dynamic Text, Expressions (Launchpad Expression language). When Rules are deprecated: use Boolean Decisions for every condition.
- **GenAI:** GenAI Connectors: a system and user prompt with field references, optional analysis of an attachment field (every file in it, in one call), a model and temperature. They take no parameters and are called from an Automation, which reads the response text and parses JSON with a JSON Transform into fields. Agents: instructions, guardrails and tone; up to five Tools of the same scope; shown in a Case Type, Data Type or Persona, or on a landing page. Tools: knowledge (Data Page) or action (Automation), scalar inputs only. The list of available LLMs (Pega defaults: a fast model and a smart model). GenAI data security. The requester's default is GenAI Connector or Agent.
- **UX:** Portals and Portal settings. Landing pages (column, list, tabbed, dashboard, banner, dynamic). Full Object Display / Full Page View, Preview. Views (form, list, partial) and View templates. Field configuration and conditional logic in Views, including single-record and list Reference and Embedded Data fields (table, field group, add/edit dialog). Widgets (Todo). Insights (charts and tables, embedded in the case UI or on landing pages). Theme, localization, web embed. Constellation DX components and Custom UX components.
- **Provided by the platform, so excluded:** DX API (APIs exposed automatically); subscriber authentication (Launchpad IDM, OIDC, SAML); subscriber and tenant isolation.
- **Testing:** Unit Test rules for Automations, Decisions, Data Pages and GenAI Connectors (set-up, assertions, clean-up; run manually from the test's own form); manual Run of Automations, Decisions, Functions and Validations; preview.
- **Building after import:** the AI Assistant in Studio (Ask, Plan and Build modes, working on a selected non-main branch) and MCP-connected coding agents (BYOA) both create and edit rules. Which rule types they can create, and which stay Studio work, is in references/10-build-prompts.md §10.2.


## Rule authoring facts the app files rely on

From the Launchpad agent skills (launchpad-build-*, launchpad-automations, launchpad-decisions,
launchpad-genai-using-ai, launchpad-using-ai). App items must respect them; Build prompts repeat
the ones that apply.

- **Automations:** step types Set, Call, For Each, When (no else), Append, Remove, Create, Return, Exit (current iteration, For Each, or the whole Automation). Inputs (parameters), Output (typed, ending with Return; or blank), and Locals (typed; scalar locals need a format; no name "Primary"; no duplicate of an input). No while loop, no try/catch, no transaction rollback. Keep to ten steps or fewer. Capture a called rule's result with a Set step. Changes to the current case in case context are saved with the case; Agent Tools, Schedulers and other out-of-context runs need "Persist changes". Embedded-context Automations read the parent through GetTopObject (read only). Context-free Automations are needed for background processing.
- **Decisions:** Expression (returns a value), Table (first matching row wins, plus a default), Builder (Boolean). Use a Boolean Decision directly (`Primary@Decision:IsX()`), never `== true`. Always a default.
- **Calculated fields** are read-only and backed by a Decision; they do not work on list items loaded from external sources.
- **Validations** fire on submit and are attached per Action (Create action, step form, or user action), optionally per outcome.
- **Actions:** a View, optional Validation, pre-processing Automation (defaults) and post-processing Automation (side effects). Optional actions are referenced from the Case Type or Stage.
- **Data Pages:** read only; single record or list; scalar parameters only; backed by a Data Connection (with a Query or REST Connector) or an Automation.
- **Fields:** scalar types, single record or list of records of a class, prompt-list (picklist) and calculated. There is no list of scalar values.
- **Expressions:** `Primary.Field`, `and`, `or`, `==`, `<>`, `isNone`, `a when condition otherwise b`, `@AppSetting:Name()`, `Scope@RuleType:Name(args)`. Text joins use `+` (no Concat). Date Functions default to GMT.
- **Event Actions** support only Create Object (create a case); the created case's workflow does the rest.
- **Rule order:** create a called rule before its caller; every rule needs a caller and a consumer (no orphan rules).
- **Runtime access:** Data Pages, Decisions, calculated fields and Tools return empty results when the user's Access Role lacks Read on a Data Type they touch.
- **Live-tenant facts (2026-12-11):** rule IDs derive from names; imported step Automations are empty placeholders; status values follow the status name; Access Conditions take scalar left sides only; Access Policies apply to every user (use parallel policies); one Full Object Display per Case Type with Decision-referenced tab visibility; portal create-menu entries need a reference scope. Details and more in references/12-post-import-reconciliation.md §12.3.


## Requester-confirmed behaviour

These points were confirmed by the requester and expand the concepts above:

- **GenAI Connector attachments:** a GenAI Connector reads every file in an
  attachment field in one call, in any format the selected model can process
  (images, PDF, DOCX and others). Never design per-file loops, and never restrict
  uploads to fewer formats than the model reads.
- **Send back for more information:** model it as a step routed to the requester,
  then (if relevant) re-assessment, then a separate review step with final
  outcomes. Use the outcomes the source has. If the source path has no final outcome (a dead end),
  propose Approve and Reject, mark them Proposed in the app files, and raise a Q- item to confirm.
  Never loop the case back to an earlier stage.
- **Sign-up:** Launchpad limits self-service sign-up. Like all authentication,
  this is out of scope (references/06-exclusions.md).

## What the Blueprint import already creates


According to Pega's "Deep Dive: Rules Created by Blueprint Import". After the first import, confirm this list in your Launchpad tenant and update `references/02` if Launchpad behaves differently.

| Area | Created automatically | Still manual (goes to app files) |
|---|---|---|
| Case Types | Stages and steps, including alternate stages such as rejection. A View for every Collect Information and Approval step. The Case data model, including primary fields. Data references. Assignment routing from Blueprint settings. | Advanced logic, custom UI, automations, decision detail, SLA detail, AI wiring |
| Data Objects (Launchpad Data Types) | Classes and fields, primary fields highlighted, link to the system of record (internal or external), sample records | Complex integrations, connectors, mappings, deeply nested embedded data |
| Personas | Access groups and roles, portals per channel, work queues for routed personas | Custom permissions, attribute-based access, fine-tuning |
| Other | Records-manager landing page, implementation-task backlog | Everything in references/03-mapping-rules.md §8.3 onward |

The import also fills gaps on its own: it creates default Views for steps that have none, adds alternate stages for approval patterns, creates placeholder data references, applies default access and applies naming conventions. App files therefore describe changes to generated assets ("change the generated View X to …"). They do not describe those assets again.

Observed on a live tenant (2026-12-11): the import can also ignore the stated scope and generate its own model (extra Case Types, Data Objects, Personas, settlement and payment stages, email notifications) under its own names. Its step Automations are empty placeholders and its calculated-field Decisions return only their default. Every app-file set therefore starts with FND-00 Reconcile the import (references/12 §12.2).

Relationships follow the same split. Blueprint lets you define Embedded fields (with their own sub-fields) and references to Cases, Data Objects and users, each with Single or Multiple records, and the import carries that structure into the application. Deeply nested Embedded Data, Data Page parameters, display settings and snapshot copying are manual (references/08-data-relationships.md §8.7.5).


## Sources (for re-verification)


- Launchpad documentation: https://docs.launchpad.io
- How to build with Launchpad Blueprint: https://launchpad.io/resources/how-to-build-with-blueprint
- Rules created by Blueprint import: https://docs.pega.com/bundle/blueprint/page/platform/blueprint-delivered/deep-dive-rules-created-blueprint-import.html
- Blueprint supporting assets: https://docs.pega.com/bundle/blueprint/page/platform/blueprint-delivered/prototyping-blueprint.html
- Blueprint Delivered authoring stages: https://academy.pega.com/topic/four-stages-authoring-blueprint-delivered/v1
- Launchpad agent skills (MCP setup, rule authoring, custom functions, Custom UX components): https://github.com/pegasystems/pega-launchpad-agent-skills. The rule authoring facts above come from these skills; when they are installed next to this skill (for example in `.agents/skills/`), re-check this file against them.
- Agent Skills specification: https://agentskills.io/specification
- OpenCode skills: https://opencode.ai/docs/skills/
- Launchpad documentation, data modelling topics (Reference and Embedded Data fields, data relationships, many-to-many, Case hierarchy): https://docs.pega.com/bundle/launchpad/page/platform/launchpad/managing-application-data.html
- Blueprint, data model for Data Objects (Embedded fields, references, Single or Multiple): https://docs.pega.com/bundle/blueprint/page/platform/blueprint/configuring-data-model-data-objects.html
- Blueprint, data model for Case Types: https://docs.pega.com/bundle/blueprint/page/platform/blueprint/configure-data-model-case-types.html
- Pega Platform, data relationships: https://docs.pega.com/bundle/platform/page/platform/data-integration/data-relationships.html
- Pega Platform, fields associated with Case and Data Objects: https://docs.pega.com/bundle/platform/page/platform/user-experience/configuring-fields-associated-with-data-objects.html
- Pega Platform, list of records Embedded Data field: https://docs.pega.com/bundle/platform/page/platform/user-experience/configuring-embedded-data-fields.html
- Pega Community, embedding versus referencing: https://community.pega.com/blog/how-your-data-likes-live-pega
- Launchpad training, Reference fields: https://www.youtube.com/watch?v=Ooj-YYDAuek
- Launchpad training, Embedded Data: https://www.youtube.com/watch?v=MUgT7pi2rR0
