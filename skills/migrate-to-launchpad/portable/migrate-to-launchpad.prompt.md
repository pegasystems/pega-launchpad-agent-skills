# Launchpad Blueprint Converter — portable prompt

Skill version 0.5.1. Assembled from the skill folder (see README, Update); rebuild it after any skill change.

Paste this whole file into any LLM chat or agent that does not support Agent Skills. Wherever the instructions say "read references/…" or "read assets/templates/…", use the matching section of this file instead. The optional script scripts/sync_product_skills.py is not included: follow the by-hand rules in references/11 instead. If you cannot read the repository, follow the "Chat-only fallback" section.

===============================================================================
SKILL INSTRUCTIONS
===============================================================================
# Launchpad Blueprint Converter

## Purpose

Read an existing application repository, plus screenshots of its screens, and produce what is
needed to rebuild it on Pega Launchpad. The output is exactly one `blueprint.md` (to create the
Blueprint) and one `app/` folder of Markdown files (build files, source inventory, traceability).

The two parts are used in sequence. The user creates the Blueprint from `blueprint.md` and imports
it into a development branch. Then the app is finished by working through `app/`: each item is a
**ready-to-paste prompt** for the Launchpad AI Assistant or an MCP-connected coding agent (BYOA),
or numbered Studio steps for the few things only a person can do in Studio. The app files must be
complete enough that nothing else needs to be designed: every rule, its contract (inputs, output,
locals), its logic, its wiring and its checks.

## When to use and when not to use

**Use** when asked to migrate, convert, re-platform or rebuild an application or codebase on Pega
Launchpad; to write a Launchpad Blueprint document from source code; or to plan Launchpad work
after a Blueprint import.

**Do not use** to build rules directly in a Launchpad tenant, to convert a Launchpad application
to another platform, or to design authentication or API exposure (Launchpad provides both).

All paths below are relative to this skill's folder. Supporting files are not loaded
automatically: read each one only at the point this file tells you to.

## Inputs and defaults

| Input | Required | Default if not given |
|---|---|---|
| Repository path | Yes | Current folder |
| Output folder | No | `launchpad-conversion/` at the repo root (never inside dependency folders) |
| Application name | No | From the README or package name, reworded in business terms |
| Business context: industry, sub-industry, department, country, language | No | Inferred from the domain and recorded as assumptions |
| Scope (modules to include or exclude) and release split | No | Whole repo, single release |
| Screenshots of the source application's screens | Asked for, always | Screenshots found in the repository (for example a `docs/screenshots` or `screenshots` folder); if none, the UI is mapped from code only and that is recorded as a GAP- item |
| Build route: Launchpad AI Assistant, BYOA agent, or both | No | Both: every prompt is written to work in either |
| Development branch name | No | "to be chosen"; the prompts tell the builder never to work on `main` |
| Refresh the Launchpad skills from the user's Launchpad environment | Asked in the question round | Yes, when a Launchpad MCP server is connected (`references/11`) |

Ask at most one short round of questions. That round **always** includes the screenshot request
below. Add other questions only about things that cannot be inferred and that change the design
(for example, which of two apps in a monorepo to convert). Otherwise assume, and record the
assumption in `app/98-source-inventory.md` (Assumptions) and `app/99` (as a Q- item if the user
should confirm it).

**Screenshot request** (use this wording or close to it):

> Please share screenshots of the application's screens: one per page, form step, dashboard,
> dialog and chat window, for each role that uses the app (for example customer and staff views).
> A folder path or attached images both work. Use test data only — no real personal data. If you
> have none, say so and I will work from the code and any screenshots in the repository.

If the interface cannot ask questions (an unattended run), do not wait: use screenshots found in
the repository, and record the missing screenshots as a GAP- item.

## Non-negotiable rules

1. `blueprint.md` uses business language only: no code identifiers, file paths, endpoints, table names, or framework or vendor names.
2. Every LLM usage becomes a GenAI Connector or an Agent with Tools. No REST connectors to LLM vendors and no custom code for LLM calls.
3. Every source screen gets a correlation card that maps it to a View, landing page or portal, and to its Case Type or Data Type, step and fields.
4. Nothing is dropped without a record. Every inventory item lands in `blueprint.md`, in an app item, or in an exclusion with evidence.
5. Authentication and API exposure are excluded. Authorization rules are kept, as Personas and access rules.
6. Hard business limits found in code (amount caps, verification gates, approval thresholds) become Decisions, Boolean Decisions, Validations or Approval steps. Never rely on prompt text alone to enforce them. Never create When rules (deprecated): every condition is a Boolean Decision.
7. Each name is defined once, in the `blueprint.md` glossary and data model, and reused exactly in every app file. Platform fields that every record already has (created and updated date and user, case ID, status, name, description, urgency, resolution data: `references/03` §8.2.1) are reused by their platform name, never added as new fields.
8. Never copy secrets, tokens, credentials or real personal data. Refer to configuration by name.
9. Use only the Launchpad concepts and rule authoring facts in `references/02`. If something has no clear equivalent, write a Q- item instead of inventing a feature.
10. Mark uncertain behaviour as Inferred or raise it as a question. Do not guess.
11. Every relationship gets an explicit decision (Reference, Embedded Data, child Case, Picklist, or not modelled) with its records (single or list), owning side and reason. Keep shared data in one place and refer to it. Copy it into Embedded Data only when a point-in-time snapshot is a stated business need, and name the snapshot.
12. Every value in the source's business logic gets a scope decision (`references/09` §9.2): state that outlives one run becomes a **Field**; a caller-supplied argument becomes an **Input parameter**; an intermediate value becomes a **Local variable** (or an inline expression); a result becomes an **Output**; a tunable constant becomes a **Configuration Setting**; plumbing is not modelled. GenAI Connectors take no parameters, so their prompt values are Fields.
13. Every app item (except GAP-, EXC- and Q-) has a **Build route** and either a self-contained **Build prompt** or **Studio steps** (`references/10`). A developer must be able to finish the app by running them in build order, without re-reading the source code.

Also always:

- Rule 3 covers every screen **except** screens that exist only for an excluded function (sign-in,
  sign-up, password reset, the application's own published service description). Those get an
  S-EXC row and an EXC- item instead of a UI- card.
- Write "verify in Launchpad Studio" next to any behaviour that `references/02` does not confirm.
- Never write inside the source repository except the output folder. Never change source files.
- The output folder contains exactly `blueprint.md` and `app/`. Write no other files or folders,
  except the product skills sync (`references/11`), which writes only to the skills root and a
  temporary folder, after the user agrees.
- Never copy screenshots into the outputs. Refer to them by file name, and never transcribe real
  personal data visible in them.
- Generate pass-2 outputs (phases 4–5) **from the inventory**, not from raw code. Return to the code
  only to fill a gap, and add what you find to the inventory first.
- **The product's skills win.** Sync the Launchpad skills from the user's environment in phase 0
  and run the alignment check before phase 3 (`references/11`). Where a synced product skill
  differs from `references/02`, `04`, `09` or `10`, follow the product skill in every output and
  record a Product delta. Without synced skills, use the bundled references and say so.

## Workflow

Work through the phases in order. Each phase ends by updating **Run state** in
`app/98-source-inventory.md`. If a run is interrupted, read Run state and continue from there.
Record this skill's `metadata.version` in Run state. If you resume a run made with a different
version, or find an older layout (an `analysis/inventory.md` file), move the inventory to
`app/98-source-inventory.md`, delete the old folder, re-read this file, and bring the existing
outputs up to the current templates before continuing. From version 0.2.x, that means: add the
S-FN table and Variable register to the inventory (read the source's logic units again), turn
WHN- items into Boolean Decisions with DEC- IDs, add a Build route and Build prompt or Studio steps
to every item, add Work package prompts, add `app/12-release-checklist.md`, and rewrite
`00-index.md` from the current template. From version 0.3.x: run the product skills sync and
alignment check (`references/11`), apply any Product deltas, and add the "Built against" stamp.

### Phase 0: set up

1. Confirm the repository path and the output folder. Create the output folder with `app/` inside it.
2. Check what this interface can do: read files, write files, view images, ask the user.
   Record it in Run state.
3. Ask the one question round, including the screenshot request (see Inputs and defaults). Then
   search the repository for screenshot images (folders named `screenshots`, `screens`, `images` or
   `assets` under docs, and image files referenced from the README). Record every screenshot found
   or supplied in Run state, with its file name.
4. Read `assets/templates/inventory.template.md` and write `app/98-source-inventory.md` from it, including
   the Assumptions block. Record the application name and business context you inferred as A- rows.
5. **Sync the product skills.** Read `references/11-product-skills-sync.md` and follow §11.2: find
   the skills archive published by the connected Launchpad environment, get it onto disk, install it
   next to this skill, and record its fingerprint in Run state. If no source works, record "not
   synced" and continue; never block the conversion on the sync.

If the interface cannot read the repository, go to **Chat-only fallback** below.

### Phase 1: reconnaissance

Read `references/01-repo-analysis-playbook.md` first. Then:

1. List the repository's top-level folders and identify the stack with the "where to look" table.
2. Read the repository in the playbook's order: docs; manifests; data layer; business layer; API layer
   (analysis only); AI layer; integrations; jobs; UI; tests; configuration names.
3. Skip dependency folders, build output, lock files, generated clients, binaries and media.
4. Move on from a category as soon as it is understood. Search the repository for the playbook's
   search hints instead of reading files end to end.
5. If this interface can view images, look at every screenshot. For each one, note the screen it
   shows, the role, the visible fields and their order and labels, the actions (buttons, links), the
   tables and their columns, charts, status labels and messages. Screenshots show what users see;
   code shows what the system does. Where they disagree, record both and mark the item Inferred. If
   images cannot be viewed, use the file names and any captions only, and say so in Run state.

### Phase 2: inventory

Still using `references/01` (section 5), record every finding in `app/98-source-inventory.md`:

- One row per finding with a source ID (`S-ENT-01`, `S-REL-01`, `S-WF-01`, `S-ACT-01`, `S-RULE-01`,
  `S-FN-01`, `S-AI-01`, `S-INT-01`, `S-UI-01`, `S-JOB-01`, `S-NTF-01`, `S-ROLE-01`, `S-CFG-01`,
  `S-TST-01`, `S-EXC-01`), evidence (`path:start-end (Symbol)`) and Basis (Evidenced or Inferred).
- One relationship register row per S-REL item, with its delete behaviour.
- One S-UI row per screen, whether it was found in code, in a screenshot, or both. Put the route or
  component in Evidence and the screenshot file names in the Screenshot(s) column (not in both).
  Every screenshot must appear in at least one S-UI row, or as an S-EXC row (for example a sign-in
  screen).
- Leave Decision, Target and Rule as "—" in phase 2. Phase 3 fills them in, in one pass over the file.
- Record every logic unit as an S-FN row and its values in the **Variable register**
  (`references/01` §5). Read `references/09-code-construct-mapping.md` §9.2 first, so you capture
  what the scope decision needs (kind, type, lifetime, readers and writers).
- Read `references/06-exclusions.md` before tagging S-EXC items.
- Write the inventory one module at a time. Update Run state after each module.

### Phase 3: design decisions

If product skills were synced, first run the alignment check in `references/11` §11.3 and record
the Product deltas in Run state. Apply them in this phase and in phases 4–6.

Read `references/02-launchpad-concepts.md`, `references/03-mapping-rules.md`,
`references/04-genai-mapping.md`, `references/05-ui-mapping.md`, `references/06-exclusions.md` and
`references/09-code-construct-mapping.md`. Read `references/08-data-relationships.md` **before
deciding any S-ENT or S-REL item**.

For every inventory row, fill in **Decision** and **Target**: Case Type, child Case Type, Data Object,
Reference (single or list), Embedded Data (single or list), picklist, Persona, stage, process or step,
integration, GenAI Connector, Agent or Tool, View, rule, job, or exclusion. For S-ENT and S-REL
rows, also record the rule number from `references/08` §8.7.2. Settle the list of Case Types, Data
Objects and Personas here, and keep it small: only what the source needs.

For every S-FN row, decide the rule(s) it becomes (Automation, Decision, Boolean Decision,
Calculated field, Validation, Data Page, GenAI Connector chain, Function, or not converted) and
where it is wired (`references/09` §9.1, §9.5). For every Variable register row, record the
Launchpad element, the exact target name and the §9.2 rule number. New Fields found this way are
added to the blueprint data model if a user sees them, otherwise to a DM- item in phase 5.

### Phase 4: write blueprint.md

Read `assets/templates/blueprint.template.md` and `references/12-post-import-reconciliation.md` §12.1,
and write `blueprint.md` from the template, using the inventory's decisions. Business language only
(rule 1). State the exact scope counts and a "Do not create" list in section 3, **and** end section 2
with one sentence naming the exact Case Types, Data Objects and Personas: Blueprint reads section 2
first and does not reliably honour section 3 alone. Use `references/08` §8.7.4 for the data model,
embedded groups and Relationships lists. Define every name once, in the data model and the glossary.

### Phase 5: write the app files

Read `assets/templates/app-index.template.md`, `assets/templates/app-file.template.md` and
`references/10-build-prompts.md`. Read `references/02` (sections "What the Blueprint import already
creates" and "Rule authoring facts") and `references/12` §12.2–§12.3 so that you include **only**
what the import does not create, describe changes to generated assets instead of repeating them,
never ask for something Launchpad cannot do, and name rules so their derived IDs are the intended
ones (no platform-name collisions).

`app/01` always starts with **FND-00 Reconcile the import** (`references/12` §12.2), and FND-00 is the
first row of the Build tracker. It is the only item that may add a file to the output folder at build
time: `app/00a-reconciliation-<branch>.md`, which maps the app files' names onto what the import
actually created. Every later item is read through that map.

Write the files in the output contract below. Use these card formats:

| File | Card formats from |
|---|---|
| `app/02` relationship cards | `references/08` §8.7.5 |
| `app/05` Automations, Decisions, Validations from S-FN items | `references/09` (Source mapping) and `references/10` §10.4 |
| `app/06` GenAI Connector cards | `references/04` and `references/10` §10.5 |
| `app/07` Agent and Tool cards | `references/04` and `references/10` §10.6 |
| `app/09` screen correlation cards | `references/05` |
| `app/99` exclusions | `references/06` |

For every item:

1. A unique ID, exact names from `blueprint.md`, at least one S- ID in its source evidence (or
   "Launchpad setup"), and Given/When/Then acceptance criteria.
2. A **Build route** (`references/10` §10.2) with the **Skills** line for BYOA agents (§10.3).
3. A **Build prompt** in the fixed structure of §10.4, or **Studio steps** (§10.8) for Studio-only
   work. The prompt is the full specification: self-contained, callee first, with every callable
   rule's Inputs, Output and Locals, its logic in the Launchpad expression language, its wiring and
   its Done-when checks.
4. A **Source mapping** table when the item comes from an S-FN item, copied from the Variable
   register.

Each UI- card names its screenshot(s), and takes the field order, labels, columns and actions from
the screenshot where one exists. Each app file starts with its **Work package prompt** (§10.7).
Write `00-index.md` last: its Session preamble, Build tracker (every buildable item, in build order)
and dependency graph come from the finished files.

### Phase 6: verify

Read `references/07-quality-checklist.md` and work through it in two parts: the **quality gates**
(judgement), then the **mechanical checks** (look-ups you do by reading the files). Fix every
failure and re-check until all pass. A failure you cannot fix becomes a GAP- or Q- item in `app/99`
and is named in the final report.

Then complete the traceability matrix and the Coverage line in `app/00-index.md`.

### Phase 7: report to the user

Use the final report format below.

## Output contract

```text
<output folder>/
├── blueprint.md                             # from assets/templates/blueprint.template.md
├── app/
│   ├── 00-index.md                          # from assets/templates/app-index.template.md: how to build, session preamble, build tracker, traceability
│   ├── 00a-reconciliation-<branch>.md       # written by the BUILDER at FND-00, never by this skill: map of app-file names onto the imported model (references/12 §12.2)
│   ├── 01-foundation-validation.md          # FND-00 reconciliation, then FND- checks against blueprint.md (Check prompts, Ask mode)
│   ├── 02-data-model-and-records.md         # DM- items: fields (including GenAI prompt fields), calculated fields, relationship cards, Data Pages, CSV seed data
│   ├── 03-access-personas-configuration.md  # ACC-, CFG- items: Access Roles, Access Conditions, Access Policies, Work Queues, Configuration Settings
│   ├── 04-integrations.md                   # INT- items: authentication profiles, REST connectors, JSON Transforms, external Data Pages, email accounts
│   ├── 05-business-rules.md                 # DEC- (including Boolean conditions), VLD-, AUT-, FUN- items
│   ├── 06-genai-connectors.md               # GEN- items: one card per LLM task (connector, JSON Transform, calling Automation)
│   ├── 07-agents-and-tools.md               # AGT-, TL- items
│   ├── 08-case-<case-type>.md               # LC- items: one file per Case Type (lifecycle wiring, routing, statuses, SLAs, optional actions, child cases)
│   ├── 09-ui-views-landing-pages-portals.md # UI- items: screen correlation cards, landing pages, Insights, portals, theme
│   ├── 10-jobs-events-notifications.md      # JOB-, NTF-, DOC- items
│   ├── 11-test-scenarios.md                 # TST- items: unit tests (Studio steps) and preview scenarios
│   ├── 12-release-checklist.md              # REL- items: build and preview, access review, tests, settings, merge, subscribers
│   ├── 98-source-inventory.md               # source inventory, S-FN, variable register, relationship register, run state (from assets/templates/inventory.template.md)
│   └── 99-gaps-exclusions-questions.md      # GAP-, EXC-, Q- items
```

- The output is exactly **one `blueprint.md` and one `app/` folder**. Nothing else is written:
  no other folders, no copied screenshots, no code.
- App files 01–12 and 99 follow `assets/templates/app-file.template.md`. `98-source-inventory.md`
  follows the inventory template; it is a reference, not a build step. Item IDs are `<PREFIX>-<NN>`
  (for example `GEN-01`) and are unique across all files.
- `<case-type>` in `08-case-<case-type>.md` is the Case Type name in lower case with hyphens.
- If a file would be empty, omit it and mark it "none found" in the Files table of `00-index.md`.
  Files 00, 01, 12, 98 and 99 are never omitted.
- Split any file longer than about 600 lines (`06a-…`, `06b-…`).
- Re-running the skill overwrites its outputs. Keep manual notes in a separate file.

## Final report format

Report to the user in this order, in plain language:

1. **Counts:** Case Types, Data Objects, Personas, GenAI Connectors, Agents, Views (UI- cards),
   logic units converted (S-FN), Build prompts and Studio-only items, and the Coverage line from
   `app/00-index.md`.
2. **Screenshots:** how many were used and from where (supplied or found in the repository), and
   which screens had no screenshot.
3. **Product skills:** synced or not, from where, the fingerprint and date, what was added or
   updated, and every Product delta (so the maintainer can update this skill's references).
4. **Main gaps and open questions:** the most important GAP- and Q- items.
5. **Exclusions:** what was excluded (authentication, API exposure, infrastructure) and why.
6. **Next steps:**
   - **In Blueprint:** paste section 1 (Application purpose) and section 2 (Functional description)
     of `blueprint.md` into those fields, and upload the whole file as a supporting asset. **Before
     importing, check Blueprint's preview** against `blueprint.md` §3–§5 (Case Types, Data Objects,
     Personas, stages) and remove or rename anything extra: Blueprint may add items despite the scope
     statement. If the imported model still differs, FND-00 reconciles it (`references/12`). Blueprint
     accepts asset formats such as PDF, DOCX, DDL and OpenAPI. If a `.md` upload is rejected, convert
     it to DOCX or PDF (for example with pandoc) and keep the headings unchanged. Key screenshots can
     also be offered as supporting assets if Blueprint accepts images (verify in Blueprint); never
     upload screenshots that show real personal data.
   - **Optional extra assets:** if the repository contains OpenAPI specs for external systems that
     the app calls, they are listed in `app/04`; offer them as extra Blueprint assets. Never upload
     the application's own API specification, because Launchpad replaces it.
   - **After import, with the AI Assistant:** select a development branch in Studio, paste the
     Session preamble from `app/00-index.md`, then for each app file paste its Work package prompt
     in Plan mode, approve, switch to Build mode and paste each item's Build prompt in the order of
     the Build tracker. Do the Studio-only items by hand when the tracker reaches them. Finish with
     `app/12-release-checklist.md`, then merge.
   - **After import, with a BYOA agent:** connect the agent to the Launchpad authoring MCP server
     (setup: `launchpad-byoa-mcp`), install the Launchpad skills from that server's skills archive
     (the sync in phase 0 already did this next to this skill), then give it the BYOA instruction
     in `app/00-index.md`.

## Chat-only fallback

If this interface cannot read the repository, ask the user to paste: the file tree, README, data
models or schemas, routes or controllers, LLM and prompt files, UI routes or pages, and
**screenshots of each screen** (attached images, if the interface accepts them). Run the same
phases on what is pasted, and record anything missing as a GAP- item. Return each output file as a
fenced block headed by its path (`blueprint.md` first, then each `app/` file), for example:

````text
<output folder>/blueprint.md
```markdown
# <Application Name>: Blueprint input
…
```
````


===============================================================================
FILE: references/01-repo-analysis-playbook.md
===============================================================================
# Repository analysis playbook

> **Read this file when:** phase 1 (reconnaissance), before reading any source file.
> Return to it in phase 2 for the inventory rules.

## 1. Reading order

Read the repository in this order. Move on from a category as soon as it is understood.
Write findings into `app/98-source-inventory.md` as you go, one module at a time.

1. README, docs, specs, ADRs and descriptions of sample data.
2. Dependency manifests, to identify the stack and where things live.
3. Data layer: ORM models, schemas, DTOs and types, the latest migration state, seeds and fixtures.
4. Business layer: services, domain logic, validators, enums, state machines, permission checks.
5. API layer, for analysis only: routes and controllers show user actions, sequences, guards and validations.
6. AI layer: LLM SDK calls or HTTP calls to model providers, prompt files and templates, tool or function definitions, agent loops, retrieval and embeddings, evaluation code, model names and settings. Look for any vendor's SDK and for environment variables that hold model API keys.
7. Integrations: outbound HTTP clients and SDKs, email and SMS, file storage, queues, webhooks.
8. Jobs: schedulers, cron, workers, event consumers.
9. UI: routes, pages, forms, tables, dashboards, modals, role-based navigation, client-side validation, chat widgets. **Then the screenshots** (supplied by the user or found in the repository): match each screenshot to a route, and note fields, labels, order, actions, tables, charts and status wording.
10. Tests: unit, integration and end-to-end tests. These are the source of acceptance criteria.
11. Configuration: environment-variable names only, and feature flags.

## 2. Never read

Dependency folders (`node_modules`, `.venv`, `venv`, `vendor`, `bower_components`), build
output (`dist`, `build`, `out`, `target`, `.next`, `bin`, `obj`), lock files, generated
clients, minified files, binaries, images and media, and caches. **Exception:** screenshots of the
application's own screens (for example `docs/screenshots/`, `screenshots/`, images referenced from
the README) are a primary input; view them. Read environment files
for **variable names only**. Never copy a value.

## 2a. Screenshots

- Search for screenshot folders (`screenshots`, `screens`, `docs/images`, `docs/assets`) and for
  image links in the README and docs. Add the user's screenshots, if any were supplied.
- Name evidence by file name, for example `screenshot 05-claim-step-2.png`. Never copy images into
  the outputs, and never transcribe real personal data visible in them.
- One screenshot can show several components (a page with a dialog open); one screen can need
  several screenshots (each wizard step, each role's view). Record every pairing.
- From a screenshot, capture: role and portal, screen purpose, field labels in display order,
  required markers, help text, buttons and links, table columns and filters, charts and KPIs,
  status labels, empty states, error and confirmation messages, branding (colours, logo).
- A screen visible only in a screenshot (no matching route found) is still an S-UI item, with Basis
  Inferred. A route with no screenshot is an S-UI item with "none" in its Screenshot(s) column.
- **Static prototypes and mock-ups** (a stand-alone HTML page, a design file export): treat each
  screen they show like a screenshot. If it matches a real screen, add it to that S-UI row as extra
  evidence. If it shows a screen the app does not implement, record an S-UI row with Basis Inferred
  and raise a Q- item ("build this screen or drop it?"). If it carries only branding, record it as
  Theme input on the portal UI- card.

## 3. Where to look, by stack

| Stack | Data layer | Business logic | Actions (analysis only) | Jobs | UI |
|---|---|---|---|---|---|
| FastAPI | `models/`, SQLAlchemy `Mapped[...]` classes, Pydantic `schemas/`, Alembic `versions/` | `services/`, `core/`, enum modules | `APIRouter` decorators (`@router.get/post`), `Depends(...)` guards | background tasks, `asyncio` workers, Celery, APScheduler | separate front end (see below) |
| Django | `models.py`, `migrations/` | `services.py`, `forms.py` (validation), signals, `permissions.py` | `urls.py`, `views.py`, DRF `viewsets`, `serializers.py` | Celery tasks, management commands | `templates/`, admin registrations |
| Flask | SQLAlchemy models, Marshmallow schemas | blueprints' service modules | `@app.route`, `@bp.route` | Celery, RQ, cron scripts | `templates/` (Jinja) |
| Express / NestJS | Prisma `schema.prisma`, TypeORM `@Entity`, Mongoose schemas, `*.dto.ts` | `*.service.ts`, guards, pipes, class-validator decorators | `router.get/post`, `@Controller` / `@Get` / `@Post` | `@Cron`, Bull/BullMQ processors, node-cron | separate front end |
| Spring | `@Entity` classes, `*Repository`, Flyway/Liquibase migrations | `@Service` classes, Bean Validation annotations, `@PreAuthorize` | `@RestController`, `@RequestMapping` | `@Scheduled`, `@KafkaListener`, `@RabbitListener` | Thymeleaf templates or a separate front end |
| .NET | EF Core `DbContext`, entity classes, `Migrations/` | services, FluentValidation, `[Authorize(Roles=…)]` | Controllers, minimal API `MapGet/MapPost` | `IHostedService`, Hangfire, Quartz | Razor pages, Blazor components |
| Rails | `app/models/`, `db/schema.rb` | models' validations and callbacks, `app/services/`, Pundit/CanCan policies | `config/routes.rb`, `app/controllers/` | ActiveJob, Sidekiq, whenever | `app/views/` |
| React | TypeScript types and interfaces, Zod schemas | hooks, form validation | API client modules (analysis only) | — | `src/pages/`, `src/routes/`, router config, `components/` |
| Next.js | TypeScript types, Zod schemas | server actions, route handlers | `app/api/**/route.ts`, `pages/api/` (analysis only) | — | `app/**/page.tsx`, `pages/`, `layout.tsx`, middleware or proxy (route guards) |
| Angular | interfaces, models | services, guards, reactive form validators | HTTP services (analysis only) | — | routing modules, `*.component.ts/html` |
| Vue | TypeScript types, Pinia/Vuex stores | composables, form validation | API modules (analysis only) | — | `router/index`, `views/`, `pages/` (Nuxt), `components/` |
| Go | structs with `db`/`json` tags, GORM models, `sqlc` queries, migrations | `service/`, `internal/`, `domain/` packages, validators | `http.HandleFunc`, Gin/Echo/Chi/Fiber routes | goroutine workers, cron libraries | separate front end, `html/template` |
| PHP / Laravel / Symfony | Eloquent models, Doctrine entities, `database/migrations` | services, Form Requests, policies, observers | `routes/web.php`, `routes/api.php`, controllers | queued jobs, `app/Console/Kernel` schedule | Blade or Twig templates, Livewire |
| Kotlin / Ktor / Micronaut | data classes, Exposed tables, JPA entities | services, validators | `routing { }`, controllers | coroutines, schedulers | separate front end |
| Serverless (AWS Lambda, Azure Functions, Cloud Functions) | DynamoDB/Cosmos table definitions, IaC resource files | each handler's body | handler triggers (HTTP) | timer and queue triggers | separate front end |
| Python apps without a web framework (Streamlit, Gradio, CLI, notebooks, scripts) | dataclasses, Pydantic models, dataframes, CSV schemas | functions and notebook cells in run order | — (widgets and CLI arguments are user actions) | `schedule`, cron entries, loops | Streamlit/Gradio widgets (each page or tab is a screen) |
| LLM agent frameworks (LangChain, LangGraph, LlamaIndex, CrewAI, AutoGen, Semantic Kernel, OpenAI Agents SDK, DSPy) | state schemas, memory classes, Pydantic output models | graph nodes, chains, agents, tools, prompt templates, routers and conditional edges | — | — | chat UI, if any |
| Mobile (Flutter, React Native, Swift, Kotlin Android) | model classes, local database schemas | view models, blocs, services | API clients (analysis only) | background tasks | screens, navigation graph |

Monorepos and mixed stacks: identify each deployable unit first, then apply its row. Stacks not
listed: apply the same categories (data, business logic, actions, jobs, UI) by searching for the
hints in section 4.

## 4. Search hints

Search the repository for these terms to find each category quickly. Then read only the matching files.

| Category | Search for |
|---|---|
| Entities and relationships | `class .*Model`, `@Entity`, `CREATE TABLE`, `ForeignKey`, `relationship(`, `references`, `@ManyToOne`, `has_many`, `belongs_to`, `cascade` |
| Lifecycles | `status`, `state`, `Enum`, `transition`, `PENDING`, `APPROVED`, `REJECTED` |
| Rules and thresholds | `validate`, `threshold`, `limit`, `max_`, `min_`, `score`, `priority`, `if .* >` |
| AI | `openai`, `anthropic`, `claude`, `gemini`, `genai`, `bedrock`, `vertex`, `nvidia`, `mistral`, `cohere`, `ollama`, `huggingface`, `transformers`, `langchain`, `langgraph`, `llamaindex`, `crewai`, `autogen`, `semantic_kernel`, `dspy`, `prompt`, `completion`, `chat`, `messages=`, `tools=`, `response_format`, `embedding`, `vector`, `_API_KEY` |
| Integrations | `httpx`, `requests`, `fetch(`, `axios`, `RestTemplate`, `HttpClient`, `smtp`, `twilio`, `s3`, `storage`, `webhook` |
| Jobs | `cron`, `schedule`, `queue`, `worker`, `celery`, `@Scheduled`, `setInterval` |
| Roles and ownership | `role`, `permission`, `authorize`, `guard`, `is_staff`, `isAdmin`, `owner`, `created_by`, `user_id ==` |
| Notifications | `send_mail`, `sendEmail`, `notify`, `sms`, `pdf`, `template` |
| Logic units (S-FN) | service and domain functions called from handlers, jobs and pipelines; `def `, `function `, `func `, `fun `, `public .*\(`; module-level constants (`UPPER_CASE =`); settings objects; `global`, class attributes holding state |
| Webhooks received | `webhook`, `callback`, `@csrf_exempt`, signature checks on incoming requests |

## 5. Inventory rules (phase 2)

- One row per finding. ID format: `S-<PREFIX>-<NN>` with two or more digits, numbered from 01 within each prefix (for example `S-AI-03`).
- Evidence: `path:start-end` and the symbol name, for example `backend/app/models/claim.py:31-90 (Claim)`.
- Mark each row **Evidenced** (seen in code) or **Inferred** (deduced; say from what).
- Relationships go into the relationship register (one row per relationship) as well as the S-REL table.
- Read each AI prompt and each scoring or routing function in full; they become GEN- cards and Decisions. For everything else, read only enough to name it and cite it.
- **Logic units (S-FN):** record one S-FN row per function, method, handler body or pipeline node that holds business logic, orchestration, an AI call or an integration call. Note who calls it (handler, job, pipeline, UI), its arguments, the locals that carry meaning, what it returns, and what it writes or calls. Skip getters, plumbing and framework glue. Read these functions in full.
- **Variable register:** for each S-FN row, add one register row per argument, meaningful local, attribute read or written, module-level variable or constant, configuration value and return value. Record kind, type, lifetime (call, request, record, session, process, configuration) and who reads or writes it. Phase 3 decides the Launchpad element with references/09 §9.2.
- Tests and fixtures: record the scenarios worth keeping (S-TST), with the expected result.
- Authentication, API exposure and infrastructure: record them as S-EXC with evidence. Do not analyse them further.
- After each module, update the **Run state** block so an interrupted run can resume.

## 6. When the repository cannot be read (chat-only)

Ask the user to paste, in this order: the file tree; the README; data models or schemas;
routes or controllers; LLM and prompt files; UI routes or pages; **screenshots of each screen**
(attached images). Build the inventory from what is pasted. Mark anything not pasted as a GAP-
item in `app/99`.


===============================================================================
FILE: references/02-launchpad-concepts.md
===============================================================================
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


===============================================================================
FILE: references/03-mapping-rules.md
===============================================================================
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


===============================================================================
FILE: references/04-genai-mapping.md
===============================================================================
# LLM usage → GenAI Connector, Agent and Tools

> **Read this file when:** phase 3 for every S-AI item, and phase 5 when writing app/06 and app/07
> (together with references/10-build-prompts.md §10.5 and §10.6).

## 8.4 LLM usage → GenAI Connector, Agent and Tools (references/04)

Any LLM call becomes a Launchpad GenAI Connector or Agent, whatever the vendor (Anthropic Claude,
OpenAI, Google Gemini, NVIDIA, Mistral, Bedrock, Azure OpenAI, local models) and whatever the
wrapper (vendor SDK, raw HTTP, LangChain, LlamaIndex, LangGraph, CrewAI, AutoGen, Semantic
Kernel, DSPy). Never a REST connector to the vendor, never custom code.

**Choosing between them:**

| Use a GenAI Connector when | Use an Agent (with Tools) when |
|---|---|
| The task is bounded, with defined inputs and outputs: extract, classify, summarize, score with a rationale, draft, translate, detect anomalies or PII, analyse an attachment | A user converses with it (chat), asks open-ended questions about case or application data, or needs multi-turn help |
| It runs at a fixed point in the lifecycle: an automated or AI step, or a call from an Automation | It must choose among several actions at run time (tool calling) |
| Its result is written to fields | It should start cases or route users to workflows (application-level assistant) |

**Deterministic first.** If the source uses an LLM for something rules can decide exactly (matching
codes, thresholds, lookups, formatting), convert it to a Decision, Function or Data Page and record
the change as a GAP- item. Keep the LLM only for genuine ambiguity, reading documents and images,
and generating text.

**Pattern mapping:**

| Source pattern | Launchpad design |
|---|---|
| Single prompt returning JSON or structured output (Pydantic or Zod schema, function-calling schema, `response_format`) | GenAI Connector whose system prompt demands JSON with exact keys, a JSON Transform that deserializes it, and a calling Automation that maps the keys to fields. Include a sample JSON. |
| Single prompt returning free text | GenAI Connector; the calling Automation sets one Text field from the response. If the text has structure (sections, lists), ask for plain HTML and show it read-only as rich text |
| Document or image extraction (one call per file, OCR then LLM, or vision call) | One GenAI Connector analysing the attachment field: it reads every file in it in one call. Add a human verification step where confidence matters. |
| Prompt variables, f-strings, template placeholders | Field references in the prompt. A connector takes no parameters: any value that is not already a scalar Field becomes a "… for Prompt" Field set by the calling Automation (references/09 §9.2 rule 3) |
| Lists or nested objects passed into a prompt | A Text helper Field filled by the calling Automation (For Each, one line per row) |
| Tool-calling loop or chat assistant | Agent. Each source tool becomes a Tool: a read-only lookup becomes a knowledge Tool on a Data Page; a state-changing action becomes an action Tool on an Automation; "create X" becomes an action Tool whose Automation creates a case of that Case Type. At most five Tools per Agent, all with the Agent's scope, scalar inputs only |
| Coordinator with sub-agents, multi-step pipeline, graph of LLM nodes | Use the Case lifecycle as the orchestrator: the coordinator becomes stages and steps; each sub-agent or node becomes a GenAI Connector with its calling Automation (or an Agent where conversation is required); shared state becomes case fields; conditional edges become Decisions; handoffs become assignments. |
| Human handoff or escalation tool | Assignment routed to a Persona or Work Queue (or an escalation child case) |
| Guards and hooks (verification before action, caps, approval thresholds) | Boolean Decisions, Decisions, Validations and Approval steps in the lifecycle, repeated in the Agent's guardrails |
| Session memory, conversation state or scratch state | Case fields (the case holds the state); Agent conversation history is managed by the platform |
| System prompts and prompt templates | Rewritten in vendor-neutral language with variables replaced by exact Launchpad field names |
| Output-format instructions inside prompts | Keep a "reply with only a JSON object" instruction, with exact keys, types and allowed values matching the JSON Transform. Drop vendor-specific schema parameters |
| Output parsing and cleaning in code (`json.loads`, schema validation, clamping, default values) | JSON Transform, then steps in the calling Automation (or a Decision Table) that apply the same cleaning; a "produced nothing" path for empty or invalid responses |
| Model IDs, temperature, max tokens | A model preference (fast and low cost → `pega-default-fast`; strong reasoning, long documents, images or user-facing text → `pega-default-smart`) and a temperature as text from "0.0" to "1.0". Pick from Launchpad's list of available models; never name the source vendor in blueprint.md |
| Embeddings, vector search, RAG | Open decision (Q- item). Options: Agent knowledge Tools over Data Pages, a REST connector to an existing retrieval service, or attached reference documents. |
| Streaming, prompt caching, token accounting, retries, client-side model routing, fallbacks between vendors | Handled by the platform; record as an EXC item |
| Evaluations, LLM-as-judge, golden data sets | Unit Test rules on the GenAI Connector and scenario tests in app/11 |
| PII masking or content filters in code | Launchpad GenAI data security plus Agent guardrails; list the sensitive fields |

**One card per LLM task.** A task is one job with one output, not one call site. When the source
used several call sites for the same job only because of the input format (for example text
extraction for typed documents and image transcription for scans), merge them into one GEN- card,
because a GenAI Connector reads all files in an attachment field, in any format the model supports.
List every merged call site and S-AI item in its source evidence. Never merge different jobs.

**GenAI Connector card (app/06).** Item fields per the app-file template. Its Build prompt (or two
prompts, references/10 §10.5) contains: purpose · owner (Case Type or Data Type) · where it runs
(Case Type › stage › step, or the Automation that calls it) · prompt input Fields to create (with
the DM- IDs) · attachment field, if any · system prompt (rewritten, ending with the JSON-only
instruction and exact keys) · user prompt with `[field: …]` references · model preference and
temperature · JSON Transform: direction, top level, sample JSON (equal to the sample output) ·
output-mapping table (JSON key → field, type, allowed values) · calling Automation: locals, steps,
failure path (empty or low-confidence result → status field and route to a human step) · wiring
step · data sensitivity · Done when, with real examples from tests or fixtures.

**Agent card (app/07).** Item fields per the app-file template. Its Build prompt contains: scope and
placement (Case Type, Data Type, Persona, or landing page) · Personas who use it · instructions
(no dynamic data) · guardrails · response style and tone · knowledge (Tools on Data Pages, and
Additional context only when every conversation needs it, with the reason) · Tools (TL- IDs, at most
five, same scope) · starter and quick-select questions · model preference · escalation path ·
where the Agent widget is added · access each Persona needs · two or three scripted acceptance
conversations (in Acceptance criteria).

**Tool card (app/07).** Item fields per the app-file template. Its Build prompt contains: name and a
description that tells the Agent when to use it (no double quotes) · type (knowledge or action) ·
backing rule (Data Page or Automation, created first) · scalar inputs with names and types matching
the backing rule · output matching the backing rule · whether it asks the user for confirmation ·
"Persist changes" on the action Automation's Set steps · constraints.


===============================================================================
FILE: references/05-ui-mapping.md
===============================================================================
# UI → Views, landing pages and portals

> **Read this file when:** phase 3 for every S-UI item, and phase 5 when writing app/09.

## 8.5 UI → Views, landing pages and portals (references/05)

| Source UI | Launchpad target |
|---|---|
| Create form or first wizard page | Create stage form (case creation fields) |
| Multi-page wizard | Process with several Collect Information steps, one form View per step |
| Step-specific form | Form View for that step (exists after import; describe only the changes) |
| Record detail page | Full Page View / Full Object Display, Details partial Views, Preview |
| Side panel or summary | Partial View (Details template), primary fields |
| Table with filters | List View on a Data Page; list-based landing page; table Insight |
| Dashboard, KPIs, charts | Insights on a dashboard landing page, or Insights in the case UI |
| Tabs | Tabbed landing page or Details (sub tabs) |
| Action buttons and modals | Step submit, optional user actions, Data Type User Actions |
| Conditional fields or sections | Conditional logic in Views (Boolean Decisions; When rules are deprecated) |
| Client-side validation | Validation rules and field settings |
| Role-based navigation | One Portal per Persona and channel, with its landing pages |
| My tasks or inbox | Todo widget, worklists, Get Next Work |
| Chat widget | Agent shown in the Case Type or Data Type, or on a landing page |
| File upload | Attachment field |
| Notification bell or toasts | Notifications, Pulse |
| Public customer form | Web self-service channel; web embed if it sits on another site |
| Brand and theme | Theme, Portal settings |
| Visual with no built-in equivalent | Custom UX component, as a last resort, flagged in app/99 |
| State management, routing, API clients, CSS frameworks | Excluded (the platform renders Views) |

**Screen correlation card (app/09), one per source screen.** These are card fields, outside the
Build prompt:

- ID; source screen (route, component files, Personas, purpose).
- Screenshot(s): file name(s), or "none — mapped from code only". Where a screenshot exists, take the field order, labels, columns, actions and status wording from it.
- Target: View type and template · owner (Case Type or Data Type) · location (stage › process › step, UX tab, Rules Library, or a landing page in a Portal).
- Created by the import? Yes, partly or no. If yes or partly, the Build prompt describes only the changes ("change the generated View X to …").
- Build route, Depends on, Fields used, Acceptance criteria, Source evidence (app-file template).

The **Build prompt** (references/10) holds the build detail, because the AI Assistant cannot see the
screenshot:

- Fields in display order, with exact names and labels. Mark new fields with their DM- ID in the card's Fields used line.
- Data sources (Data Pages and parameters).
- For each Reference and Embedded Data field: display mode, columns, row View, who may add, edit, delete and reorder, search fields and Data Page parameters (references/08-data-relationships.md §8.7.6).
- Actions: submit step, optional action, user action, start case or run automation.
- Visibility and editability conditions (Boolean Decision IDs and names).
- Validations (validation rule IDs and names).
- Read-only AI output shown as rich text (paragraph display, read only) when the connector returns HTML.

Landing pages, Insights, Portals and Theme get UI- items of their own, with Build prompts naming the
Persona, the Portal, the pages in navigation order, and each Insight's measure, dimension and filter.
Branding seen in screenshots (colours, logo) goes into a Theme item; logo files are uploaded in
Studio (Studio steps).


## 8.7.6 Correlating relationships with Views (references/05)

| Source UI pattern | Field | Display in the View |
|---|---|---|
| Dropdown or typeahead filled from another entity | Reference (single) | Dropdown for short lists; autocomplete for long lists, with the search fields named |
| Dependent dropdowns (a customer, then that customer's policies) | Reference whose Data Page parameter comes from the first field | Parameter mapping in the UI- card |
| Multi-select of existing records (chips, checkbox list) | Reference (list) | Table with row selection (verify the multi-select options) |
| Grid with "add row", or repeating form rows | Embedded Data (list) | Table editable in rows for a few columns; table with an add/edit dialog (and its row View) for many fields; field group list for a few card-style rows. State who may add, edit, delete and reorder |
| Nested sub-form (an address block) | Embedded Data (single) | Field group |
| Read-only "related items" tab on a detail page | Reverse Reference field, or a list View over a Data Page | Table in the Full Object Display or a Details tab |
| Link to another record | Reference (single, read-only) | Link to the record's preview or full page |
| Sub-tasks with their own status shown on the parent | Child Cases | Child case list on the parent |
| "Create new" button beside a picker | Reference plus a Data Type User Action, or the Create stage of a Case Type | Verify in Launchpad Studio |


===============================================================================
FILE: references/06-exclusions.md
===============================================================================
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


===============================================================================
FILE: references/07-quality-checklist.md
===============================================================================
# Quality gates

> **Read this file when:** phase 6, after all outputs are written. Work through the quality gates (11.1), then the mechanical checks (11.2). Every box must be ticked, or the failure recorded as a GAP- or Q- item.


## 11.1 Checklist the skill must pass before it finishes

**Coverage**

- [ ] Every S- item appears in the traceability matrix with a target.
- [ ] Every app item cites at least one S- item, or is marked "Launchpad setup".
- [ ] Every S-FN item has Variable register rows, and every register row has a Launchpad element.

**Correlation**

- [ ] Case Type, Data Object, Persona, stage, step and field names in the app files match blueprint.md exactly.
- [ ] Every field used by a View, connector, Agent or rule exists in blueprint.md or is created by a DM- item.
- [ ] Every AI, automation or decision step in blueprint.md is wired, by an LC- item, to a GEN, AGT, AUT or DEC item.
- [ ] Every Tool used by an Agent is defined and points to an existing Data Page or Automation.
- [ ] Every source screen has a UI- card, except screens that exist only for an excluded function (sign-in, sign-up, password reset, the app's own service description), which are S-EXC and EXC- items.
- [ ] Every screenshot (supplied or found in the repository) appears in an S-UI or S-EXC row, and every UI- card names its screenshot(s) or says "none — mapped from code only".
- [ ] The output folder contains exactly `blueprint.md` and `app/` (with `app/98-source-inventory.md`), and no copied screenshots.

**Relationships**

- [ ] Every S-REL item has a rule number from references/08-data-relationships.md §8.7.2, a decision, its records (single or list), the owning side and a reason.
- [ ] Shared data lives in one Data Type and is referenced. Embedded copies of shared data exist only as named snapshots with a copy step.
- [ ] No relationship is modelled in both directions by hand.
- [ ] Embedded Data in blueprint.md is at most one level deep; deeper levels are DM- items.
- [ ] Every Reference and Embedded Data field placed in a View has its display settings in a UI- card's Build prompt.
- [ ] Every Reference to an external system of record has its Data Page and integration in app/04.

**Code constructs (references/09)**

- [ ] State that outlives one rule run is a Field; caller-supplied values are Input parameters; intermediate values are Locals or inline expressions; tunable constants are Configuration Settings; plumbing is not modelled.
- [ ] No GenAI Connector has parameters; every prompt value is a Field, and multi-record values reach the prompt through a Text helper field.
- [ ] Data Page and Tool inputs are scalar. No Field or Local is a list of plain values.
- [ ] No Automation needs a while loop, recursion, try/catch or rollback; each such source construct has a stated replacement or a Q- item.

**Build prompts (references/10)**

- [ ] Every item except GAP-, EXC- and Q- has a Build route; Assistant routes have a Build prompt (FND-: a Check prompt); Studio-only routes have Studio steps.
- [ ] Every Build prompt is self-contained: exact names, values, messages, prompt texts and table rows; no "as above"; no source file paths, code identifiers or vendor names.
- [ ] Rules in each prompt are listed callee first, with Inputs, Output and Locals for every callable rule, and a "Wire it" line.
- [ ] Each Automation in a prompt has ten steps or fewer, captures results with Set steps, and states its failure path.
- [ ] Every condition is a Boolean Decision; no prompt asks for a When rule.
- [ ] Every GEN- item follows references/10 §10.5 (prompt fields, connector, JSON Transform, calling Automation, wiring).
- [ ] Every Agent has at most five Tools of its own scope; every action Tool's Automation persists its changes.
- [ ] Every app file has a Work package prompt listing its items in build order.
- [ ] `00-index.md` has the Session preamble and a Build tracker row for every buildable item, in build order.

**Exclusions**

- [ ] No item builds sign-in, identity, tokens or sessions, or exposes API endpoints.
- [ ] Authorization rules from the source are carried over as Persona and access items.
- [ ] No REST connector goes to an LLM provider; all LLM use is GEN or AGT.

**blueprint.md hygiene**

- [ ] No code identifiers, paths, endpoints, table names or framework names.
- [ ] Each Case Type has a description, a starter, creation fields, stages (including alternate stages), steps with type and performer, and a data model.
- [ ] The scope counts match the items listed.
- [ ] Section 2 ends with one sentence naming the exact Case Types, Data Objects and Personas (references/12 §12.1).
- [ ] `app/01` starts with FND-00 Reconcile the import, and FND-00 is the first Build tracker row (references/12 §12.2).
- [ ] No rule is named so that its derived ID collides with a platform rule (Description, Name, Status, ID, Resolved-Completed, Resolved-Rejected), or its prompt says to read back the created ID (references/10 §10.4 rule 12).

**Item quality and safety**

- [ ] Each item has a rule type, location, build route, Build prompt or Studio steps, evidence and acceptance criteria.
- [ ] Inferred behaviour is labelled, and unknowns are Q- items.
- [ ] No secrets, tokens, credentials or real personal data appear anywhere, including inside prompts.

## 11.2 Mechanical checks (do these by reading the files)

These are look-ups, not judgement. Work through them in order. Keep scratch lists (all item IDs,
all S- IDs, all blueprint names) in your working notes, never in the outputs. Every check must pass.

**M1. Layout.** The output folder holds exactly `blueprint.md` and `app/`. `app/` holds only
`.md` files. Files `00-index.md`, `01-foundation-validation.md`, `12-release-checklist.md`,
`98-source-inventory.md` and `99-gaps-exclusions-questions.md` exist. Every other file in the
output contract either exists or is listed as "none found" in the Files table of `00-index.md`.
There is at least one `08-case-<case-type>.md`. No file is longer than about 600 lines (split
`06a-…`, `06b-…` when needed).

**M2. Headings.** `blueprint.md` has sections 1–10 with the template's headings. `00-index.md` has:
How to use, Build with the Launchpad AI Assistant, Build with a BYOA agent, Session preamble,
Build order, Files, Build tracker, Dependency graph, Traceability matrix, Coverage.
`98-source-inventory.md` has: Run state, Assumptions, the S- tables (including S-FN), Variable
register and Relationship register. Every other app file has `## Work package prompt` (except
`99`) and `## Items`.

**M3. IDs.** Item IDs are `<PREFIX>-<NN>` with a prefix from the app-file template (FND, DM, ACC,
CFG, INT, DEC, VLD, AUT, FUN, GEN, AGT, TL, LC, UI, JOB, NTF, DOC, TST, REL, GAP, EXC, Q), and each
is defined once, as a `### <ID>: <Name>` heading. No WHN- IDs. Source IDs are `S-<PREFIX>-<NN>`,
each defined once in an S- table of the inventory (it may appear again in the Relationship
register and the Variable register).

**M4. References.** Every item ID and every S- ID mentioned anywhere in the outputs is defined
(M3). Fix the reference or add the missing item.

**M5. Traceability.** Every S- ID in the inventory appears in the first column of the
traceability matrix in `00-index.md`, with a target.

**M6. Relationship register.** Every S-REL item has a register row. Each row has: a Rule of 1–7,
or U for links to users (references/08-data-relationships.md §8.7.2); a Decision; an Owning side;
and a Reason. Nothing is left as "—".

**M7. Banned in blueprint.md.** None of these words, even in plain sentences: endpoint, API
(except "DX API" and "exposing APIs"), JSON, table, router, foreign key, join table, database, SQL,
ORM, migration, controller, repository, UUID. None of these names (case-sensitive): React, Next.js,
Angular, Vue, Django, Flask, FastAPI, Express, NestJS, Spring, Rails, Laravel, .NET, PostgreSQL,
Postgres, MySQL, MongoDB, Redis, Supabase, Firebase, OpenAI, Anthropic, Gemini, NVIDIA, Bedrock,
Llama, GPT, Claude, Mistral, LangChain, LangGraph, AWS, Azure, GCP, Docker, Kubernetes, Python,
TypeScript, JavaScript, Java, Node.js, Golang, SQLAlchemy, Prisma, Zustand, Tailwind, nor any other
framework, product or vendor name. No `snake_case` or `camelCase` words, file paths, code blocks
or backticks. Write "list" or "records" instead of "table", "stored records" instead of
"database", "system" instead of "API".

**M8. Names.** In every item, each segment of **Owner and location** (split at "›") is an exact
name from `blueprint.md` (Case Type, stage, process, step, Data Object, Persona, landing page), or
contains one of: Rules Library, landing page, Portal, UX tab, Automation, Data Page, Launchpad
setup. Each name in **Fields used** is a field in `blueprint.md` or is created by a DM- item.

**M9. Item completeness.** Every item except GAP-, EXC- and Q- has: Launchpad rule(s), Owner and
location, Build route, a Build prompt (FND-: Check prompt) or Studio steps, Acceptance criteria and
Source evidence. Items that cite an S-FN item have a Source mapping table. Every item cites at
least one S- ID or says "Launchpad setup". GAP-, EXC- and Q- items follow their own formats in
the app-file template.

**M10. Screenshots.** Every screenshot listed in Run state maps to an S-UI or S-EXC item. Every
UI- card names its screenshot(s), or says "none — mapped from code only". No image file is in the
outputs.

**M11. Secrets.** No API keys (for example strings starting `sk-` or `AKIA`), private keys, tokens
(long strings starting `eyJ`), passwords, connection strings or real personal data, anywhere.

**M12. Prompt shape.** Every Build prompt is a fenced `text` block with the labelled parts of
references/10 §10.4 in order (Goal, Context, Prerequisites, Create or change, Wire it, Rules, Done
when). No Build prompt contains: a file path, `{{`, `&&`, `||`, `== true`, `param.`, `local.`,
"When rule", "as above", or an S- ID used as the only source of detail.

**M13. Build tracker.** Every item with a Build route appears exactly once in the Build tracker of
`00-index.md`, and no tracker row lists an item before an item in its Depends on line.

**M14. Variable register.** Every register row's S-FN exists, and its Launchpad element is one of
the values listed in the inventory template; every Target that is a Field is in `blueprint.md` or
created by a DM- item; every Target that is a Platform field is in references/03 §8.2.1.

**M16. Platform fields.** No Field in `blueprint.md` or in any DM-/Create step is named ID, Name,
Business ID, Status, Description, Urgency, Create Date Time, Update Date Time, Create User, Update
User, Resolved Timestamp or Resolved User. No Build prompt describes a platform value in words
("the case's create date", "the case ID", "the case status") without naming its platform field.

**M15. Product skills.** Run state has a Product skills line (synced, unchanged or not synced) and
a Product deltas table. `00-index.md` has the matching "Built against" line. If skills were synced:
every skill on a Skills line exists in the synced set, and every Product delta is applied (no
output still states the bundled version of that fact). If not synced: `app/99` has the GAP- item
from references/11 §11.2.


===============================================================================
FILE: references/08-data-relationships.md
===============================================================================
# Relationships: References, Embedded Data and child Cases

> **Read this file when:** phase 3, before deciding any S-ENT or S-REL item; phase 4 for the data model and Relationships lists; phase 5 for relationship cards (app/02) and display settings (app/09).

## 8.7 Relationships: References, Embedded Data and child Cases

How records relate decides the Views, Data Pages, reports and AI inputs that follow, so settle it in blueprint.md: Blueprint creates these fields and the import carries them into the application. The requester's principle applies throughout: keep data in one place and refer to it.

## 8.7.1 How each construct works

| Construct | What the field holds | Where the data lives | Records | Typical display in a View | Use for |
|---|---|---|---|---|---|
| Reference → Data Type | The key of the referenced record or records; other values are read through the Data Type's Data Page | Once, in the Data Type (Launchpad records or an external system of record) | Single or list | Dropdown, autocomplete or table to choose; a link to the record when read-only | Shared master data: customers, policies, products, providers |
| Reference → Case Type | The IDs of other cases | In the other case, which keeps its own lifecycle | Single or list | Link to the case; table of linked cases | Peer cases: related claims, "duplicate of", a follow-up raised separately |
| Embedded Data (single record) | The values themselves, inside the owning case or record | Only in the owner; it does not change when other records change | Single | Field group | Value objects (address, bank details) and point-in-time snapshots |
| Embedded Data (list of records) | Rows inside the owning case or record | Only in the owner | List | Table editable in rows or through a dialog, field group list, read-only table | Child rows owned by one parent: line items, injuries, AI-extracted findings |
| Child Case (case hierarchy) | A separate case created by the parent's process | In the child, with its own stages, assignments and SLAs | Many children per parent | The child's own Views; child cases listed on the parent | Work that needs its own lifecycle, owner or SLA |
| User Reference | A user of the application | Platform user records | Single | Search box or dropdown | A person chosen by role (adjuster, reviewer). Blueprint offers it; verify what the import creates in Launchpad |
| Picklist | One value from a fixed list | The field definition | Single | Dropdown or radio buttons | Labels with no attributes that business users do not maintain |

**Behaviour the skill relies on** (verify the items marked "verify"):

- Launchpad's field type is called Reference. It points to a Data Type or a Case Type and captures one record or a list of records. Views show it as a dropdown (or autocomplete) or as a table.
- When a field references an object, Launchpad adds a Reference field to the referenced object's data model (the reverse field). Model each relationship once, on the side that holds the key, and use the reverse field for "related items" lists. After import, check the reverse field's name in app/01 and rename it in app/02 if needed.
- Embedded Data is stored inside the owning Case or Data record. It suits data that users enter on that record and that no other record needs. A Data Type's structure can be reused as Embedded Data, so the same Data Type can be referenced in one field and embedded as a snapshot in another.
- Every Reference reads its records through a Data Page. For an external system of record, that Data Page is backed by an integration (app/04). Filtered or dependent choices use Data Page parameters.
- An embedded table can show columns from a nested single-record Embedded Data field. A list inside a list cannot be a table column; it needs its own View (the add/edit dialog or a field group). This is Pega Platform behaviour; verify in Launchpad.
- Pega Platform documents that reference fields do not support create, update and delete operations directly. In Launchpad, creating or editing a referenced record from inside a case needs a Data Type User Action or an Automation (verify).
- Pega Platform's Query field (a read-only list from a Data Page with parameters) is not listed in the Launchpad documentation. Use the reverse Reference field, or a list View or Insight over a Data Page.
- Data Types can have their own Lifecycle (processes, child Cases, Automations). Master data that needs only a simple maintenance flow can stay a Data Type with a Lifecycle instead of becoming a Case Type.
- In Blueprint, a new field is a scalar type, Attachment, User Reference, an Embedded field (with its own sub-fields) or a Case or Data reference. Embedded fields and references take "Number of Records": Single or Multiple. The import carries this structure into the application; deeply nested Embedded Data is manual work after import.

## 8.7.2 Decision procedure

Apply these rules to every S-ENT and S-REL item. Take the first rule that fits and record its number in the inventory.

1. **Own lifecycle** (status, assignee, approvals, SLA): Case Type. If another case's process creates it and waits for or rolls up its result, make it a child Case. Otherwise link the two with a Reference → Case Type.
2. **Shared or maintained on its own** (several parents point to the same record; users pick it rather than type it; it has its own admin screens, CRUD endpoints or imports; it must always show current values): Data Type, linked by a Reference (single or list).
3. **Owned** (exactly one parent; created and edited only inside the parent; deleted with the parent; never searched or reported on its own): Embedded Data (single or list).
4. **Point-in-time copy needed** (price at order time, address at submission, policy terms on the loss date, an AI result as produced): keep the Reference for choosing the record, and add an Embedded Data snapshot that an Automation fills at a named step (an AUT- item). Do not add snapshots "just in case".
5. **Derived read-only list** (open claims for this customer, a case's documents): do not store it. Use the reverse Reference field, or a list View or Insight over a Data Page with a parameter.
6. **Enumeration:** a label only becomes a Picklist. If it has attributes (limits, SLA days, an active flag) or business users maintain it, use a Data Type and a Reference. If it varies by subscriber, use Configuration Settings.
7. **Still unclear:** raise a Q- item that states both options and the trade-off.

**Links to users** (a reviewer, an assignee, an owner, `created_by`): none of rules 1–7 applies. Decide with the "Key to the users table" row in §8.7.3 (User Reference for a person chosen by role; routing for assignees; `created_by` and `updated_by` not modelled), and record **U** in the Rule column.

**Tie-breakers:**

- If rules 2 and 3 both seem to fit, choose the Reference, so the data stays in one place.
- If the source reports across child rows independently of their parents (for example, totals by category across all claims), prefer a Data Type that references the parent, or raise a Q- item. Check Insight support for Embedded Data in your version.
- Child Cases are for work, not for data. Do not turn a child table into a child Case unless rule 1 applies.

## 8.7.3 Source signals

| Source signal | Decision | Notes |
|---|---|---|
| Many-to-one foreign key to a table with its own CRUD (for example, a claim's policy) | Reference (single) on the entity that holds the key | The reverse list appears on the target |
| One-to-many collection with cascade delete and no endpoints of its own (for example, claim lines) | Embedded Data (list) | An ordering column becomes "allow reordering" in the View |
| One-to-one table or value object always loaded with the parent (address, bank details) | Embedded Data (single) | |
| One-to-many where the rows have a status, an assignee or their own endpoints | Child Case Type | Data sharing goes to app/08 |
| Join table with only the two keys | Reference (list) on the side where users choose | Check "Creating many-to-many relationships between objects" in the Launchpad documentation |
| Join table with its own fields (role, share, dates) | Embedded Data list on the owning side, each row holding a Reference plus the extra fields; or an association Data Type if the link is shared or reported | |
| Key to the users table (`assigned_to`, `reviewer_id`) | User Reference for people chosen by role; routing rules for assignees | `created_by` and `updated_by` are not modelled (the platform records audit data) |
| Self-reference (`parent_id`) | Reference to the same Data Type | A tree display is a Q- item |
| Polymorphic link (a target type plus a target id) | Comments become Pulse; files become Attachment fields; otherwise one Reference per target type, or a Q- item (check "Dynamic referencing in Case Types and Data Types") | |
| JSON column with a known shape | Embedded Data (single or list), generated from a JSON sample | |
| JSON column with no fixed shape (metadata, raw payloads) | Not modelled; Text if users must read it; a Q- item if logic depends on it | |
| Lookup or enum table | Rule 6 | |
| Data fetched from an external API and not stored | Data Type with an external system of record, plus a Reference | Data Page and integration in app/04 |
| LLM structured output that is a list (extracted items, risk factors) | Embedded Data (list) as the GenAI Connector's output target | Map it in the GEN card |
| Denormalised copy (a customer name stored on the claim) | Drop it and show the referenced field, unless it is a deliberate snapshot (rule 4) | |
| Totals or counts kept in sync by code | Calculated fields over the Embedded Data or Reference list | app/02 |

## 8.7.4 In blueprint.md

- Fill the Type and Records columns of each data model table: Reference → <Data Object or Case Type>, Embedded → <group>, User Reference or Attachment, with Single or Multiple.
- Define each embedded group's fields in a table directly under the data model. Go one level deep only.
- Add a short Relationships list in plain words: "Each Claim refers to one Policy, chosen from existing policies." "Each Claim holds several Claim Lines, entered on the claim." Name each snapshot and say when it is taken.
- List child cases on the Case Type's "Parent/child cases" line, with when they are created.
- Never write "foreign key", "join table", "ID column" or table names.

## 8.7.5 In the app files

| File | What to specify |
|---|---|
| app/01 | Each relationship arrived with the right type, target and records; note the reverse fields the import created |
| app/02 | One relationship card per S-REL item that needs work after import (see below) |
| app/04 | The Data Page and integration behind each Reference to an external system of record |
| app/05 | Validations on rows and lists (at least one line, no duplicate entries, totals within a limit); Automations that copy snapshots or create referenced records |
| app/06, app/07 | GenAI Connector outputs that fill Embedded Data lists. For Agents, check "Fields supported by Case Agents"; where a Reference or Embedded Data field is not supported, add a knowledge Tool over a Data Page |
| app/08 | Child Case creation, fields prefilled in the child, values passed back to the parent, and whether the parent waits for its children |
| app/09 | Display settings for every Reference and Embedded Data field (references/08-data-relationships.md §8.7.6) |

**Relationship card (app/02):** DM- ID · the relationship in words · kind (Reference, Embedded Data or child Case) and records · owning side · reverse field name · Data Page and parameters for filtered or dependent choices · snapshot fields, with the step and the AUT- item that copies them · nested Embedded Data deeper than one level · many-to-many set-up · retirement behaviour (usually an "active" flag and a filtered Data Page instead of deleting shared records; raise a Q- item if the source cascades deletes into shared data) · uniqueness (business key fields) · calculated fields over lists · load order for CSV seed data (referenced Data Types first) · source evidence. The card's settings go into its Build prompt (references/10); CSV seed data loading is Studio steps.

## 8.7.6 Correlating relationships with Views (references/05)

| Source UI pattern | Field | Display in the View |
|---|---|---|
| Dropdown or typeahead filled from another entity | Reference (single) | Dropdown for short lists; autocomplete for long lists, with the search fields named |
| Dependent dropdowns (a customer, then that customer's policies) | Reference whose Data Page parameter comes from the first field | Parameter mapping in the UI- card |
| Multi-select of existing records (chips, checkbox list) | Reference (list) | Table with row selection (verify the multi-select options) |
| Grid with "add row", or repeating form rows | Embedded Data (list) | Table editable in rows for a few columns; table with an add/edit dialog (and its row View) for many fields; field group list for a few card-style rows. State who may add, edit, delete and reorder |
| Nested sub-form (an address block) | Embedded Data (single) | Field group |
| Read-only "related items" tab on a detail page | Reverse Reference field, or a list View over a Data Page | Table in the Full Object Display or a Details tab |
| Link to another record | Reference (single, read-only) | Link to the record's preview or full page |
| Sub-tasks with their own status shown on the parent | Child Cases | Child case list on the parent |
| "Create new" button beside a picker | Reference plus a Data Type User Action, or the Create stage of a Case Type | Verify in Launchpad Studio |

## 8.7.7 Relationship register in app/98-source-inventory.md

| S-REL | From | To | Source form | Records | Delete behaviour | Evidence | Rule (8.7.2) | Decision | Reason |
|---|---|---|---|---|---|---|---|---|---|

Source form is one of: foreign key, join table, owned collection, JSON, self-reference or polymorphic link.

## 8.7.8 Worked example (illustrative names, not taken from the repository)

| Relationship | Decision | Why |
|---|---|---|
| Claim → Policy | Reference (single) → Policy Data Type | Shared master data that must stay current |
| Claim → Policy Snapshot | Embedded Data (single), copied at submission | The decision uses the terms in force on the loss date |
| Claim → Claim Lines | Embedded Data (list) | Owned by the claim; entered by the claimant or extracted by a GenAI Connector |
| Claim → Fraud Review | Child Case | Its own assignee, SLA and outcome |
| Claim → Related Claims | Reference (list) → Claim | Peer cases with their own lifecycles |
| Claim → Adjuster | User Reference, plus routing | A person chosen by role |
| Customer → Claims | Reverse Reference field, not modelled by hand | A derived list |

## 8.7.9 Pitfalls

- Embedding shared master data. The copies go stale.
- Modelling both directions by hand. Launchpad already adds the reverse field.
- Referencing data that the business needs frozen at a point in time.
- Keeping technical key fields as visible fields. The Reference holds the key.
- Nesting Embedded Data deeper than one level in blueprint.md.
- Making every child table a child Case.
- Storing lists that can be derived.


===============================================================================
FILE: references/09-code-construct-mapping.md
===============================================================================
# Code constructs → Launchpad elements

> **Read this file when:** phase 2, before recording S-FN items and the Variable register; phase 3,
> for every S-FN item and every Variable register row; phase 5, when writing the Source mapping
> and Build prompt of any item that comes from an S-FN item.

The other mapping files decide **what** a feature becomes (a Case Type, a GenAI Connector, a View).
This file decides **how the code inside it** becomes Launchpad rules: which values become Fields,
which become rule parameters, which become local variables, and which control-flow and library
constructs have a Launchpad equivalent. It applies to any language: the terms below (function,
argument, local, attribute, module) have an equivalent in every stack.

## 9.1 Launchpad's execution model, in code terms

| Code concept | Launchpad concept |
|---|---|
| A persisted object with a lifecycle (status, assignee, approvals) | A Case (Case Type rule, Category Case). Stages are phases, steps are states, action outcomes are transitions; Case Status is the system-managed status enum |
| A persisted object without a lifecycle | A Data record (Data Type) |
| An object's attributes | Fields on the Case Type or Data Type |
| A method on that object (`self`, `this`) | A rule scoped to that class (AppliesTo = the Case Type or Data Type). Inside it, `Primary` is the object |
| A static or free function that does not need an object | A context-free (library) rule: an Automation, Decision or Data Page with no AppliesTo object |
| A function body with steps | An Automation (ordered steps: Set, Call, For Each, When, Append, Remove, Create, Return, Exit) |
| A pure function that returns a value | A Decision (Expression, Table or Builder). If its only input is the object's own fields, also consider a Calculated field backed by that Decision |
| A predicate (returns true or false) | A Boolean Decision (Builder). When rules are deprecated; never create them |
| A read query (select … where …) | Query + Data Connection + Data Page (scalar parameters only), or the reverse Reference field |
| A request handler's input model | The View of the step or action (the View declares the writable fields) plus a Validation on the Action |
| A request handler's side effects after save | Post-processing Automation on the Action or step |
| Default values before a form opens | Pre-processing Automation on the Action or step |
| A call to an LLM | A GenAI Connector, invoked from an Automation (references/04) |
| A call to another system | Integration System + REST Connector + JSON Transform + Data Connection (references/03 §8.3) |
| A background job or queue consumer | An Automation step later in the lifecycle, a Scheduler running a context-free Automation, or a child Case for parallel work |

## 9.2 Variable scope decision (the Variable register)

Apply these rules, in order, to every value that a business-logic function reads or writes
(arguments, locals, attributes, module-level variables, constants, configuration, return values).
Take the first rule that fits and record it in the Variable register of
`app/98-source-inventory.md`.

1. **The object itself** (`self`, `this`, the entity passed as the first argument, the record
   loaded by id at the top of the function): **Primary**. Scope the rule to that class. Do not
   add it as a parameter.
2. **State that must outlive one rule run**: it is stored on the entity; read by another step,
   another rule, a View, a report or routing; shown to a user; kept across a multi-page form,
   a session or an AI pipeline (orchestrator state, scratch dicts, "context" objects); or used
   in a GenAI prompt. → **Field** on the Case Type or Data Type that owns the state. Name it in
   business terms; reuse an existing blueprint.md field if one holds the same fact.
3. **A value the caller supplies and that differs per call** (an argument that is not the object
   itself): → **Input parameter** of the rule. Keep it scalar when the rule is a Data Page or is
   called by a Tool (an object argument becomes its scalar ID, resolved inside the rule through a
   Data Page). GenAI Connectors take **no** parameters: such an argument becomes a Field (rule 2)
   that the calling Automation sets before the call.
4. **The current user** (`request.user`, `current_user`, `principal`): not a parameter. Read it in
   the rule through the platform's current-user Data Page (launchpad-design-patterns, "Read
   current user data").
5. **The function's result**: → **Output** of the rule. Automation: typed Output and a final
   Return step. Decision: its result type. Data Page: single record or list. If the function only
   changes the object, the Automation has no Output (blank output mode) and sets Primary's Fields.
6. **An intermediate value used only inside one function** (counters, accumulators, temporary
   lists, a parsed response, a created child record): → **Local variable** of the Automation,
   with its type (scalar, single record of a class, or list of a class). If it is used once,
   write the expression inline instead. Prefer a List or Math Function over a loop that only
   accumulates (Count, Sum, Average, Max, Min, Filter, Sort, All).
7. **A value that is the same for every record but that the business or a subscriber may change**
   (thresholds, limits, rates, base URLs, feature flags, model choice, prompt switches):
   → **Configuration Setting**, read with `@AppSetting:Name()`. Never copy the value, only the name.
8. **A fixed business constant used by one rule** (a weighting, a fixed label): → a literal in
   that one Decision or Automation, recorded in its item. If two rules need it, use rule 7.
9. **A secret** (API keys, passwords, tokens): → an **Authentication Profile** (by name), or
   excluded if it only served an LLM vendor or the excluded authentication.
10. **Technical plumbing** (database sessions, HTTP clients, loggers, retry counters, caches,
    locks, request and response objects, framework context): → **Not modelled**. Record it once
    as an EXC- item per category, not per variable.

**Type rules that change the decision:**

- A list of plain values (`list[str]`, `string[]`, tags) cannot be a Field or a local: Launchpad
  has no list of scalars. Use an Embedded Data list with one Text field, or a single Text field
  (one value per line) when the values are only displayed or sent to a prompt.
- A dict or map with known keys becomes Embedded Data with those fields; with unknown keys, Text
  (holding JSON) only if a user must read it, otherwise not modelled (or a Q- item).
- Money stored as minor units becomes Currency in major units; durations become Integer with the
  unit in the field name, or Date/DateTime arithmetic with Date and DateTime Functions.
- Nullable values: test with `isNone` (a field set to 0 or "" is not None).

## 9.3 Control flow and statements

| Source construct | Launchpad construct | Notes |
|---|---|---|
| Assignment `x = expr` | Set step (one Set step may hold several assignments) | To capture another rule's result, use Set with the call on the right-hand side, never a Call step |
| Call for side effects only | Call step (Automation, Decision, Function, Data Page, Data Connection, JSON Transform) | |
| `if` | When step with child steps | There is no else: add a second When with the negated condition |
| `if/elif/else` chain, `switch`, `match`, mapping dict | Decision Table (first matching row wins; default row) and one Set step | Put thresholds in the table, not in the Automation |
| Ternary | `a when condition otherwise b` | |
| `for x in collection` | For Each step | `continue` → Exit "Current iteration"; `break` → Exit "For each step" |
| `while` / loop until condition | No while step. Rewrite as For Each over a bounded list, a Function, or a process loop through steps | Raise a Q- item if the loop is unbounded |
| Recursion | No equivalent. Flatten into a For Each, or a Function as a last resort | Q- item |
| Early `return value` | Return step (typed Output) | |
| Early `return` in a void function | Exit step ("Automation") | A blank-output Automation cannot use Return |
| Append to a list / remove from a list | Append step (child steps set the new row's fields) / Remove step | |
| Create a record or child object | Create step; bind its Target to a local if later steps need it | Child cases: see references/08 and launchpad-design-patterns (parent/child) |
| List comprehension / filter / map | `List@Function:Filter(list, define { X as T -> condition })`, then For Each for mapping | |
| `sum`, `len`, `max`, `sort`, `any`, `all` | `Math@Function:Sum/Max/Min/Average`, `List@Function:Count/Sort/All` | |
| String formatting, f-strings, templates | `+` concatenation in an expression | There is no Concat function |
| Regular expression checks | `Text@Function:MatchesRegex` | |
| Date and time arithmetic | Date and DateTime Functions (`AddDate`, `DaysBetween`, `Now`, `TodayWithTimeZone`) | Functions default to GMT |
| Boolean operators `&&`, `||`, `!` | `and`, `or`, `<>` / negated condition; equality is `==` | Never `== true` on a Boolean Decision |
| Try/except, error codes | No try/catch and no rollback. Check inputs first (`isNone`, Boolean Decisions), write a status or failure Field, and route to a human step | State the failure path in the item |
| Transactions across several records | No transaction. Order the steps so the case record is written last, or add compensating steps | Note it in the item |
| Retries, back-off, time-outs, rate limits | Platform concerns for GenAI and integrations | EXC- item; a business retry becomes an optional action ("Rerun …") |
| Raise a validation error / return HTTP 400 or 422 with a message | Validation rule on the Action, with the same message | |
| Raise a permission error / return 403 | Access Role or Access Condition and Access Policy | references/06 keeps authorization |
| Assertions and guards before a state change | Validation, or a Boolean Decision that gates the step or optional action | Non-negotiable rule 6 |
| Logging, metrics, tracing | Not modelled (case history, field history and the platform tracer cover it) | EXC- item |
| Async/await, threads, task queues, workers | An Automation step (the case continues when it finishes), a Scheduler, or child Cases for parallel work | Concurrency settings are EXC- items |
| Event handlers, signals, model hooks (before save, after save) | Pre- or post-processing Automation on the Action, or a Calculated field | |
| Decorators that check roles | Access Roles | Authentication decorators are EXC- items |
| Interfaces, strategy classes, polymorphic subclasses | One Automation or Decision per variant, chosen by a Decision Table; or Class specialisation (verify in Launchpad Studio) | Q- item when subtypes have different fields |
| Utility functions used by many features | Context-free Decisions, Automations or Functions | Prefer the platform's Functions; custom code Functions are a last resort |
| Unit tests of a function | Unit Test rule (Automations, Decisions, Data Pages, GenAI Connectors only) | Studio only; manual run |

## 9.4 Library calls

| Source library use | Launchpad | Item file |
|---|---|---|
| ORM queries and repositories | Query, Data Connection, Data Page (list or single record); reverse Reference fields for "related items" | 02 |
| ORM `save`, `update`, `delete` on the current object | Nothing: the step's View and the case save persist it. In an Automation run outside the case save (an Agent Tool, a Scheduler), use "Persist changes" on the Set step | 05 |
| HTTP or SDK client to an external system | Integration System, REST Connector, JSON Transform, Data Connection, Authentication Profile; an Automation or Data Page calls it | 04 |
| HTTP or SDK client to an LLM vendor (any vendor, any wrapper library) | GenAI Connector plus its calling Automation and JSON Transform | 06 |
| Embeddings, vector stores, retrieval | Q- item (references/04) | 99 |
| JSON parse or serialise | JSON Transform (Deserialize or Serialize; the input parameter is named "JSONString"; deserialize into a shared result Data Type, references/12 §12.3) | 04 / 06 |
| File storage (S3, blob, disk) | Attachment field; Attachment Functions for system-created files | 02 |
| PDF or document generation | Document Template plus the platform's PDF Automation | 10 |
| Email or SMS send | Correspondence + Email Account + Send Email or Send Notification Automation | 10 |
| Cron, schedulers | Scheduler running a context-free Automation under an Access Group | 10 |
| Webhook receiver | Event Trigger + Event Action (Create Object only), then the created case's workflow does the work | 10 |
| ID or number generators, sequences | Case ID prefix, or an Automation (references/03) | 05 |
| Caching | Data Pages; otherwise not modelled | — |
| Feature flags and environment configuration | Configuration Sets and Settings | 03 |

## 9.5 Where the converted rule is wired

Every rule needs a caller and a consumer (launchpad-build-general, "No orphan rules"). Decide the
caller from **where the source calls the function**:

| The source calls the function from | Wire the Launchpad rule as |
|---|---|
| A create or submit request handler | Post-processing Automation of that step's Action, or an Automation step right after the step |
| A form's load or "new" handler | Pre-processing Automation of that step's Action |
| An orchestrator or pipeline after a state change | An Automation step in the process, in the source order |
| A background job started by a user action | An Automation step after the step that started it (the case waits for it) |
| A UI computed value or a model property | Calculated field (backed by a Decision) shown on a View |
| A UI visibility or enablement check | A Boolean Decision on the View field, region or action |
| Several places | A context-free or class-scoped rule called from each place; list every caller in the item |
| Nowhere reachable (dead code) | Not converted; record it as an EXC- or GAP- item with evidence |

## 9.6 Worked example (illustrative names)

Source (any language):

```text
PRIORITY_HIGH_SEVERITY = 75                      # module constant
def classify_priority(claim, severity_score):     # claim = the entity
    risk = claim.fraud_risk_level                  # attribute read
    if risk == "high": label = "investigation"
    elif severity_score > PRIORITY_HIGH_SEVERITY: label = "investigation"
    elif risk == "low" and severity_score < 50: label = "fast_track"
    else: label = "standard"
    claim.priority = label                         # attribute write
    return label
```

Variable register rows:

| Name | Kind | Launchpad element | Target | Reason (rule §9.2) |
|---|---|---|---|---|
| claim | argument (entity) | Primary | Motor Claim | 1 |
| severity_score | argument | Field | Severity Score | 2: shown to the adjuster and used by routing |
| PRIORITY_HIGH_SEVERITY | module constant | Literal in one rule | Determine Claim Priority | 8 (rule 7 if the business tunes it) |
| risk | local | Inline expression | `Primary.FraudRiskLevel` | 6: used once |
| label | local | Not needed | Decision result | 5 |
| claim.priority | attribute | Field | Claim Priority | 2 |
| return value | return | Output | Determine Claim Priority result (Text) | 5 |

Resulting rules: a Decision Table **Determine Claim Priority** (scoped to Motor Claim, inputs read
from Primary, rows in source order, default "Standard Review"), and a Set step
`Primary.ClaimPriority = Primary@Decision:DetermineClaimPriority()` in the Automation that the
source's orchestrator called, wired as an Automation step in the Assessment stage.


===============================================================================
FILE: references/10-build-prompts.md
===============================================================================
# Build prompts for the AI Assistant and BYOA agents

> **Read this file when:** phase 5, before writing any app file, and phase 6 for the prompt checks.
> Every app item (except GAP-, EXC- and Q-) gets a **Build route** and either a **Build prompt**
> (for rules an assistant can create) or **Studio steps** (for work only a person can do in Studio).

## 10.1 Who runs the prompts

The `app/` folder is executed after the Blueprint import, on a development branch (never `main`),
by one of:

| Route | What it is | How it uses an item |
|---|---|---|
| **AI Assistant** | Launchpad Studio's built-in assistant. Modes: Ask (questions, read-only), Plan (drafts a plan and task list for approval), Build (creates and edits rules on the selected branch) | The developer pastes the work-package prompt in Plan mode, approves the plan, switches to Build, then pastes each item's Build prompt in order. The assistant cannot read the `app/` files, so every prompt must be self-contained |
| **BYOA agent** | Any coding agent connected to the Launchpad authoring MCP server, with the Launchpad skills installed from that server's skills archive (so they match the environment; fallback github.com/pegasystems/pega-launchpad-agent-skills; MCP setup: the `launchpad-byoa-mcp` skill) | The agent reads `app/00-index.md`, then works through items in build order: loads the skills named in the item's Build route, checks the dependencies exist, runs the Build prompt, and ticks the Build tracker |
| **Studio** | A person in Launchpad Studio | Follows the item's numbered Studio steps |

Write one prompt that works for both the AI Assistant and a BYOA agent. The only BYOA-specific
part is the **Skills** line in the Build route.

## 10.2 Choosing the route

Classify each item by the rule types it creates. Use these plain-language classes. They reflect the
Launchpad authoring assistant's published capabilities when this file was written; when product
skills are synced, the alignment check (references/11 §11.3) corrects them for this run:

| Class | Rule types | Item gets |
|---|---|---|
| **Assistant** | Automation, Decision, Validation, Field, Case Type, Data Type, Stage, Process, Action, Data Page, Query, Data Connection, REST Connector, JSON Transform, Authentication Profile, Email Account, Correspondence, Configuration Set, Configuration Setting and Setting Value, Service Level Agreement, Access Group, Access Role, Access Policy, Work Queue, View, Portal, Theme, Insight, Dynamic Text, GenAI Connector, Agent, Tool | Build prompt |
| **Assistant, then check in Studio** | Function, Scheduler, Integration System, Case Status, Access Condition, CORS Policy, Content Security Policy, Class, Full Object Display, Document Template, Notification | Build prompt, plus "Check in Studio" lines in Done when |
| **Studio only** | Event Trigger, Event Action, Unit Test, data records (use CSV import), Custom UX component, language pack, Persona rule edits, Correspondence format | Studio steps; no Build prompt. Prompts for other items that depend on it say "requires <ID> to be done in Studio first" |
| **Do not build** | When rule (deprecated: use a Boolean Decision) | Never appears |

An item that mixes classes is split: the Studio-only part becomes its own item.

Secrets (passwords, client secrets, API keys) are never in a prompt. The prompt creates the
Authentication Profile with placeholders described in words, and the Done-when line tells the
developer to enter the values in Studio.

## 10.3 Skills line for BYOA agents

Always: `launchpad-general`, `launchpad-build-general`, `launchpad-plan-and-build`,
`launchpad-build-rule-authoring-limitations`, `launchpad-build-rule-schema`,
`launchpad-build-expressions`. Then add the skills for each rule type the item creates:

| Rule type | Skills |
|---|---|
| Field, Calculated field | `launchpad-build-field`, `launchpad-datamodel-field-types`, `launchpad-calculated-fields` |
| Reference, Embedded Data, relationships | `launchpad-datamodel-relationships`, `launchpad-case-data-modeling` |
| Business key, primary fields, picklists, attachments | `launchpad-datamodel-business-keys`, `launchpad-datamodel-primary-fields`, `launchpad-datamodel-picklists`, `launchpad-datamodel-attachments` |
| Case Type, Stage, Process, Action, routing | `launchpad-workflow-modeling`, `launchpad-build-casetype`, `launchpad-build-stage`, `launchpad-build-process`, `launchpad-build-action` |
| Automation | `launchpad-automations`, `launchpad-build-automation` |
| Decision | `launchpad-decisions`, `launchpad-build-decision` |
| Validation | `launchpad-validations`, `launchpad-build-validation` |
| Data Page, Query | `launchpad-datamodel-datapage`, `launchpad-build-datapage`, `launchpad-build-query` |
| Integration (REST, JSON Transform, Data Connection, Authentication Profile) | `launchpad-integration`, `launchpad-build-integrations-rest-connector`, `launchpad-build-integrations-json-transform`, `launchpad-build-integrations-data-connection`, `launchpad-build-authentication-profile` |
| GenAI Connector | `launchpad-genai-using-ai`, `launchpad-build-gen-ai-connect` |
| Agent, Tool | `launchpad-using-ai`, `launchpad-build-agent`, `launchpad-build-tool` |
| View, case view, Full Object Display | `launchpad-workflow-ux-view`, `launchpad-workflow-ux-case-view`, `launchpad-build-view`, `launchpad-build-full-object-display` |
| Portal, landing page, Insight, Theme | `launchpad-user-experience`, `launchpad-ux-pages`, `launchpad-build-portal`, `launchpad-build-insight`, `launchpad-build-theme` |
| Personas, Access Role, Access Group, Access Policy, Work Queue | `launchpad-security`, `launchpad-datamodel-user-personas`, `launchpad-build-access-role`, `launchpad-build-access-group`, `launchpad-build-access-control-policy`, `launchpad-build-workqueue` |
| Configuration Settings | `launchpad-build-configuration-rules` |
| Service Level Agreement | `launchpad-build-servicelevelagreement` |
| Email, Correspondence, Notification | `launchpad-emails`, `launchpad-build-correspondence`, `launchpad-build-email-account` |
| Dynamic Text | `launchpad-build-dynamic-text` |
| Function (built-in or custom code) | `launchpad-function`, `launchpad-custom-function` |
| Event Trigger, Event Action (Studio steps) | `launchpad-event-trigger`, `launchpad-event-action` |
| Unit tests (Studio steps) | `launchpad-unit-tests` |
| Known patterns (current user, parent/child wait, JSON arrays) | `launchpad-design-patterns` |

## 10.4 Prompt structure (fixed)

Write each Build prompt as a fenced `text` block with exactly these labelled parts, in this order.
Omit a part only when it says "if any".

```text
Goal: <one sentence: the business outcome, in Launchpad terms>
Context: <Case Type or Data Type, stage › process › step or Rules Library location; the source
         behaviour being replaced, in one sentence, without code identifiers>
Prerequisites (must already exist; if any is missing, stop and tell me): <rules and fields, by exact name>
Create or change, in this order:
1. <Rule type> "<Name>" — scoped to <class | context-free>
   - Inputs: <name (type, required)> … | none
   - Output: <type> | none (changes Primary)
   - Locals: <name (type)> … | none
   - Logic: <numbered steps using Automation step types, or the decision table rows, or the
     validation conditions and messages, written in the Launchpad expression language>
2. <next rule>
Wire it: <where each new rule is called or shown: step, action pre/post-processing, View, field>
Rules: Use the exact names above. Do not rename or recreate fields, stages or steps from the
       Blueprint import. Do not create any rule not listed here. <item-specific constraints>
Done when: <2–4 checks the assistant or developer can verify, including one Given/When/Then run>
```

Writing rules:

1. **Self-contained.** Repeat the exact field names, values, messages, prompt texts and table rows
   the rule needs. Never write "as specified above" or refer to an item ID as the only source of
   detail. Item IDs may appear in brackets for traceability.
2. **Launchpad names only.** Use Case Type, Data Type, stage, step, field and Persona names exactly
   as in `blueprint.md`, and the rule names defined in the app files. No source file paths, code
   identifiers, framework names or vendor names. When a field's ID may differ from its display
   name, write the display name; the assistant resolves the ID.
3. **Callee first.** List rules so that a rule is created before any rule that calls it. Fields
   come before the rules that read them; Decisions before the Automations that call them; the
   GenAI Connector and JSON Transform before the Automation that calls them; Tools before Agents;
   Work Queues before the routing that uses them.
4. **Contracts are explicit.** Every callable rule states its Inputs, Output and Locals with types,
   taken from the Variable register (references/09 §9.2). Data Page and Tool inputs are scalar.
   GenAI Connectors have no inputs.
5. **Expression language.** `Primary.FieldName`; `and`, `or`, `==`, `<>`; `isNone`;
   `a when condition otherwise b`; `@AppSetting:Name()`; `Primary@Decision:Name()`;
   `@DataPage:Name(param)`; Functions such as `List@Function:Count(…)`. No `&&`, `||`, `!`,
   `===`, `param.` or `local.` prefixes, and never `== true` on a Boolean Decision.
6. **Automation shape.** Ten steps or fewer per Automation (split and call a second Automation if
   longer). Capture another rule's result with a Set step that calls it, not a Call step. No else:
   use a second When with the negated condition. A typed Output ends with a Return step; a blank
   Output uses Exit to stop early. Say "Persist changes" on Set steps only when the Automation runs
   outside the case save (Agent Tools, Schedulers, Data Page sources) or writes locals that must
   survive. Embedded-context Automations read the parent case through GetTopObject and cannot
   write to it.
7. **Conditions are Boolean Decisions.** Name them `Is…`, `Has…` or `Can…`. Never ask for a When rule.
8. **Failure path stated.** For every GenAI, integration or Automation step whose result can be
   empty, say what happens (status Field, fallback Decision, route to a human step). There is no
   try/catch and no rollback.
9. **Wiring is part of the prompt.** Every new rule has a caller and a consumer ("No orphan rules").
10. **Small enough.** One prompt creates or changes at most about five rules. Split larger items.
11. **Verify-in-Studio items** carry "check in Studio" in Done when, never as an instruction to guess.
12. **Names make the IDs.** A created rule's ID is derived from its name (PascalCase, spaces
    removed), and a name that collides with a platform rule gets a numeric suffix
    (references/12 §12.3). Choose names whose derived ID is the one later prompts use, avoid
    platform names (Description, Name, Status, ID, Resolved-Completed, Resolved-Rejected), and write
    "read back the created rule's ID before referencing it" in Done when for such names.
13. **Status logic matches both forms.** Imported Case Status rules have a rule ID without spaces
    and a name with spaces; logic and Insight filters on the case status match both (or use
    "starts with").
14. **Platform fields by name.** Created/updated date and user, case ID, status, name, description,
    urgency and resolution data are platform fields (references/03 §8.2.1). Prompts name them
    (`Primary.CreateDateTime`, `Primary.BusinessID`, `Primary.Status`) and list them under
    Prerequisites as "platform field …"; they never create them and never leave the name to Studio.

## 10.5 GenAI Connector build pattern (use for every GEN- item)

A GenAI Connector accepts no parameters, returns a GenAI Exchange record, and is called from an
Automation. Build each GEN- item as this chain, in this order:

1. **Prompt input Fields** (DM- items, if any): one Field per value the prompt needs that is not
   already a scalar Field. Multi-record values (Embedded Data lists, Reference lists) cannot go
   into a prompt directly: add a Text "… for Prompt" field, filled by the calling Automation with
   one line per row (For Each + Set with `+`). Keep these fields off user Views.
2. **GenAI Connector** scoped to the owning Case Type or Data Type:
   - System prompt: the rewritten source system prompt, then "Reply with only a JSON object and
     nothing else: no markdown, no code fences. Use exactly these keys: …" with each key, its type
     and allowed values. Keys are the target field names without spaces.
   - User prompt: text with field references written as `[field: <Field Name>]`. The prompt tells
     the assistant to insert each one as a field reference, never as `{{…}}` text.
   - Attachments: "Analyse the attachment field <Field Name>" when the source sent files, images or
     documents. One connector reads every file in the field in one call; never loop over files.
   - Model: `pega-default-fast` for simple, speed-sensitive tasks; `pega-default-smart` for
     reasoning, long documents, images or user-facing text, unless the developer picks another
     available model. Temperature as text: "0.0"–"0.3" when the source needs repeatable output,
     "0.8"–"1.0" for creative text, "0.6" when the source states nothing. Record the source's
     model and temperature only as a preference, never the vendor name.
3. **JSON Transform** (Deserialize, top level OBJECT) with a sample JSON equal to the card's sample
   output. A transform deserializes into a class: define one shared result Data Type (for example
   "AI Assessment Result") holding every key the application's connectors return, with scores as
   Decimal so `0.85` parses, and lists as Embedded Data lists of the target groups; scope every
   transform to it. Name the input parameter "JSONString". Skip the transform when the response is
   a single text value.
4. **Calling Automation** "Run <Connector Name>" scoped to the owning class, no Output:
   - Locals: `Response` (Text), `Result` (single record of the shared result Data Type).
   - Steps: (1) Set the prompt input fields, if any. (2) Set `Response` =
     `Primary@GenAIConnect:<ConnectorID>().Responses[1].Message.Content`, with an error handler that
     applies the failure path and exits. (3) When `Response isNone`: apply the failure path, then
     Exit. (4) Remove code fences from `Response` (Text ReplaceAll of "```json" and "```").
     (5) Set `Result` = the JSON Transform called with "JSONString" = `Response`, with the same
     error handler. (6) One Set step that copies each mapped field from `Result` to `Primary`, or
     removes and appends rows for list outputs. (7) Normalise values the source cleaned up (ranges,
     unknown picklist labels → default), using a Decision where there is a table.
5. **Wiring:** the Automation is the step's Automation (an "AI step" in blueprint.md), or is called
   from the stage's orchestration Automation, in source order.

Write steps 2–4 in one Build prompt when the connector has three or fewer output keys; otherwise
use two prompts (connector and transform; then the Automation and wiring).

## 10.6 Agent and Tool build pattern

- Create in order: the Data Pages (knowledge) and Automations (actions) → one Tool per source tool
  → the Agent → the Agent widget on the Case's Full Object Display, Data Type or landing page.
- At most five Tools per Agent, all with the Agent's exact scope. Tool inputs are scalar only;
  wrap object inputs with a scalar-input Automation. Action Tool Automations use
  "Persist changes" on every Set step whose update must survive.
- System instructions contain no dynamic data. Case data reaches the Agent through a knowledge Tool
  (preferred) or, only when every conversation needs it, Additional context.
- Landing-page Agents need context-free Tools; case Agents use case-scoped Tools.
- Done when includes: each Persona that uses the Agent has Read (and, for actions, Update or Create)
  access to every Case Type and Data Type the Tools touch.

## 10.7 Work-package prompt (one per app file, Plan mode)

Each app file starts with a work-package prompt for the AI Assistant's Plan mode (BYOA agents use it
as their task list). It lists every item of the file in build order with a one-line outcome and
ends with: "Draft a plan with one task per item, in this order, plus a final build and preview
validation task. Do not build anything yet. After I approve, I will paste each item's detailed
prompt in Build mode."

## 10.8 Studio steps (Studio-only items)

Numbered click paths starting from a Studio designer or the Rules Library, for example:
"1. Rules Library › App Logic › Event Triggers › Add. 2. Name: … 3. …". Include every value to
enter, the order relative to other items, and a Done-when line. Never ask the developer to guess.

## 10.9 Worked examples (illustrative names)

**Decision + wiring (from a scoring function):**

```text
Goal: Set Claim Priority from fraud risk and damage severity, so claims route to the right review.
Context: Case Type Motor Claim, stage Assessment, process Assess Claim, step Determine Claim Priority.
         Replaces the source's priority classification after the AI assessment.
Prerequisites (must already exist; if any is missing, stop and tell me): fields Fraud Risk Level,
         Severity Score, Claim Priority, Priority Reasoning on Motor Claim.
Create or change, in this order:
1. Decision "Determine Claim Priority" — scoped to Motor Claim, Decision Table
   - Inputs: none (reads Primary) · Output: Text
   - Rows, first match wins:
     1. Primary.FraudRiskLevel == "High" → "Investigation"
     2. Primary.SeverityScore > 75 → "Investigation"
     3. (Primary.FraudRiskLevel == "Low") and (Primary.SeverityScore < 50) → "Fast Track"
     Default → "Standard Review"
2. Automation "Set Claim Priority" — scoped to Motor Claim
   - Inputs: none · Output: none (changes Primary) · Locals: none
   - Logic: 1. Set Primary.ClaimPriority = Primary@Decision:DetermineClaimPriority()
Wire it: make "Set Claim Priority" the Automation of step Determine Claim Priority.
Rules: Use the exact names above. Do not rename or recreate fields, stages or steps from the
       Blueprint import. Do not create any rule not listed here. Thresholds 75 and 50 are exclusive.
Done when: Running the Decision with High / 10 gives Investigation; Medium / 75 gives Standard
       Review; Medium / 76 gives Investigation; the step shows the Automation in Case Designer.
```

**Validation (from request-schema checks):**

```text
Goal: Refuse an incident date in the future on the Describe Incident step.
Context: Case Type Motor Claim, stage Submission, step Describe Incident.
Prerequisites (must already exist; if any is missing, stop and tell me): field Incident Date.
Create or change, in this order:
1. Validation "Validate Incident Details" — scoped to Motor Claim
   - Condition: Primary.IncidentDate > Date@Function:Today()
     Message on Incident Date: "The incident date cannot be in the future"
Wire it: add the Validation to the Validation tab of the Describe Incident step's form.
Rules: Use the exact names above. Do not create any rule not listed here.
Done when: Submitting Describe Incident with tomorrow's date shows the message; today is accepted.
```


===============================================================================
FILE: references/11-product-skills-sync.md
===============================================================================
# Product skills: sync and alignment

> **Read this file when:** phase 0 (sync), before phase 3 (alignment), and in phase 6 (checks).
> Goal: every run uses the Launchpad skills that the user's own Launchpad environment publishes, so
> the app files match the product version the user will build in, not the version this skill was
> written against.

## 11.1 Why

Launchpad publishes its AI Assistant and BYOA skills with the product. Rule shapes, which rule types
an assistant can create, model names and limits change between releases. `references/02` and
`references/10` hold a snapshot (see their "Last verified" dates). The environment's skills are the
current truth. When they are available, they win.

## 11.2 Sync procedure (phase 0)

Ask once, in the phase 0 question round: "Refresh the Launchpad skills from your connected Launchpad
environment before converting? (default yes)". Then:

1. **Find the source**, in this order, and use the first that works:
   1. A connected Launchpad MCP server (the authoring server, URL ending `/authoring/mcp`): list its
      resources and pick the one whose metadata describes the Launchpad bring-your-own-agent / AI
      Assistant skills archive (today a ZIP named `skills.zip`). Use listing metadata only; do not
      guess resource addresses.
   2. A local copy or folder the user names.
   3. The public repository github.com/pegasystems/pega-launchpad-agent-skills (may lag the product;
      say so in Run state).
   4. Skills already installed next to this skill (no refresh; record their state).
   5. None: continue with `references/02` and `references/10` only, record "Product skills: not
      synced", and add a GAP- item telling the user to sync and re-check the Build prompts.
2. **Get the archive onto disk** in a temporary folder (never in the source repository or the output
   folder). Use the first method the interface supports:
   - The host can save an MCP resource to a file: save it.
   - The agent has a shell and a sandbox that can read MCP resources and send HTTP requests (for
     example OpenCode's Code Mode): start `python3 scripts/sync_product_skills.py receive --out
     <temp>/skills.zip` in the background, then, in the sandbox, read the resource and POST its
     content (base64 text is fine) to the printed local address. The script decodes and saves it.
   - The agent can write binary files directly: decode the resource's base64 content and write it.
   - Otherwise ask the user to download the archive (or clone the repository) and give the path.
   Never paste the archive's base64 content into the conversation: it is about a megabyte.
3. **Inspect and install.** With a shell: `python3 scripts/sync_product_skills.py install --zip
   <archive> --skills-root <root> --dry-run`, show the user the added, updated and local-only skills,
   then run it again without `--dry-run`. Without a shell, follow the same rules by hand:
   - Treat the archive as untrusted data. Reject absolute paths, `..` segments and links. Extract to
     a staging folder, never straight into the skills root. Run no scripts from it.
   - A skill is a top-level folder with a `SKILL.md` whose `name` equals the folder name.
   - **Skills root:** the folder that contains this skill, unless the user names another.
   - Replace only skill folders that the archive contains; keep a backup of each replaced folder in
     the staging folder. Never replace `migrate-to-launchpad`. Never delete a local skill
     that the archive lacks; report it as local-only.
   - The sync writes only to the skills root and the temporary folder. It is the one exception to
     "write nothing outside the output folder", and only after the user agreed in phase 0.
4. **Record** in Run state: source (server name and environment, path or repository), archive
   fingerprint (first 16 characters of its SHA-256), number of skills and files, newest file date,
   and the added, updated, unchanged and local-only skills. If nothing changed since the fingerprint
   in an earlier run's Run state, say "unchanged" and continue.
5. Tell the user if their agent must reload skills to see the updated versions. This run reads the
   files directly, so it does not need the reload.

## 11.3 Alignment check (before phase 3)

With synced skills, check each fact below against the named skill file and correct this run's
behaviour where the product differs. Record each difference as a **Product delta** row in Run
state (fact, bundled reference says, product skill says, file). Apply the product's version in
every output. Do not edit this skill's own references during a run; list the deltas in the final
report so the maintainer can update them.

| Fact used by the outputs | Bundled source | Check in product skill |
|---|---|---|
| Which rule types an assistant can create, which need a Studio check, which are Studio only | references/10 §10.2 | `launchpad-build-rule-authoring-limitations` and its capability matrix (internal guidance: use it to classify, never quote its category names in outputs) |
| Skill IDs on each item's Skills line | references/10 §10.3 | Folder names in the synced set; map new skills to their rule types, drop removed ones |
| When rules deprecated; conditions as Boolean Decisions | references/02, 10 | `launchpad-workflow-business-rules`, `launchpad-decisions` |
| GenAI Connector: no parameters, output record, response path, attachment analysis, default models, temperature format | references/02, 04, 10 §10.5 | `launchpad-build-gen-ai-connect`, `launchpad-genai-using-ai` |
| Agent and Tool limits: Tools per Agent, scope matching, scalar Tool inputs, Persist changes, placement | references/04, 10 §10.6 | `launchpad-build-agent`, `launchpad-build-tool`, `launchpad-using-ai` |
| Automation step types, step limit advice, locals, Return/Exit rules, Persist changes | references/02, 09, 10 | `launchpad-automations`, `launchpad-build-automation` |
| Data Page parameters scalar only; list modes | references/02, 09 | `launchpad-build-datapage` |
| Field modes; no list of scalar values | references/02, 03, 09 | `launchpad-build-rule-schema`, `launchpad-build-field` |
| JSON Transform input name and top-level structure | references/10 §10.5 | `launchpad-build-integrations-json-transform`, `launchpad-automations` |
| Expression syntax (operators, isNone, ternary, AppSetting) | references/02, 10 §10.4 | `launchpad-general` (expression language resource), `launchpad-build-expressions` |
| Event Action types | references/02, 03 | `launchpad-event-action` |
| Unit test scope and how tests run | references/02 | `launchpad-unit-tests` |
| AI Assistant modes, branch rules, final build task | references/10 §10.1 | `launchpad-plan-and-build` |
| What the Blueprint import creates | references/02 | `launchpad-newproject`, `launchpad-guide-app-readiness` (verify in Studio if neither says) |

Read only the files in this table, and only the sections that state the fact. If a skill in the
table is missing from the synced set, keep the bundled fact, add "verify in Launchpad Studio" where
it is used, and record a Product delta "skill missing".

## 11.4 Stamp the outputs

- `app/98-source-inventory.md` Run state: the sync record and the Product delta table.
- `app/00-index.md`: the "Built against" line (product skills fingerprint, date, source, or
  "not synced") and the BYOA instruction's refresh step.
- If the user later syncs a newer archive, the "Built against" fingerprint tells them which outputs
  to re-check: re-run the skill from phase 3 with the new skills, using the existing inventory.


===============================================================================
FILE: references/12-post-import-reconciliation.md
===============================================================================
# Post-import reconciliation and live-tenant authoring facts

> **Read this file when:** writing `blueprint.md` (phase 4, §12.1), writing `app/01` and
> `app/00-index.md` (phase 5, §12.2), and whenever a builder (AI Assistant or BYOA agent) starts on
> a branch after the Blueprint import (§12.2–§12.4).
> Source: a full BYOA build of a converted application on a live Launchpad tenant, 2026-12-11.

## 12.1 Blueprint does not honour scope statements on its own

Observed: `blueprint.md` §3 said "exactly 1 Case Type, 0 Data Objects and 2 Personas" and listed a
"Do not create" set. Blueprint still generated 3 Case Types, 11 Data Objects, 6 Personas, a
settlement and payment flow, placeholder Automations and email notifications, all with its own
names. The app files then named rules that did not exist.

What helps, in order of effect:

1. **Put the scope in the fields Blueprint reads first.** Section 2 (Functional description, pasted
   into Blueprint's own field) must end with one plain sentence that names the exact Case Types,
   Data Objects and Personas, for example "The application has exactly one case type, Motor Claim;
   no data objects; and two personas, Claimant and Claims Adjuster." Section 3 in the uploaded asset
   is weaker.
2. **Tell the user to check Blueprint's preview before importing**: compare the Case Types, Data
   Objects, Personas and stages with `blueprint.md` §3–§5 and delete or rename extras in Blueprint.
   This is cheaper than any repair after import.
3. **Never assume the import matches.** Every set of app files starts with a reconciliation step
   (§12.2). If the import differs, either re-import or reconcile; the user chooses.

## 12.2 Reconciliation step (FND-00), run by the builder before any other item

Write FND-00 as the first item of `app/01-foundation-validation.md` and the first row of the Build
tracker. Its Build prompt (Ask mode / read-only for BYOA) is:

```text
Before building, compare what the Blueprint import created on this branch with blueprint.md.
List this application's own Case Types (with Category), Data Types, Personas, each Case Type's
stages, processes and steps, statuses (rule ID and name), work queues, access groups and portals.
Filter by this application's namespace: rule listings also return platform rules.
If they match blueprint.md, say so and continue with FND-01.
If they differ, stop and propose a reconciliation map, then wait for my approval:
- which imported Case Type hosts each blueprint Case Type;
- which imported stage, process and step hosts each blueprint stage and step (reuse, replace nodes, skip);
- which imported fields are exact equivalents (same meaning and type) and which blueprint fields must be created;
- which imported statuses are reused for each blueprint status, and which must be created;
- which imported work queues, access groups and portals are reused;
- which imported rules stay unused (list them for later cleanup; never delete without approval).
After approval, write the map to app/00a-reconciliation-<branch>.md and read every later item through it.
```

`app/00a-reconciliation-<branch>.md` is the only file a builder adds to the output folder. Its
sections: what the import created; host decision; lifecycle map; status map (rule ID, name, label);
field map (reused, created); access map; rule-name policy; cleanup list.

Reconciliation defaults that worked:

- Keep the blueprint's names for new rules (traceability to items). Reuse an imported rule only
  when it is an exact equivalent, and fill imported placeholders when the item names the same step.
- Replace imported process nodes rather than adding parallel processes; skip (do not delete)
  imported stages the source does not have, with a stage skip condition that always applies.
- Reuse imported statuses; key status-based logic on both the status rule ID and its name (§12.3).
- Leave extra imported Case Types, Data Types and Personas untouched and list them for cleanup.

## 12.3 Authoring facts verified on a live tenant

These extend references/02 "Rule authoring facts". Build prompts repeat those that apply.

**Identity**

- A created rule's `RuleResolutionID` is derived from its **Name** (PascalCase, spaces removed),
  not from the ID supplied. Name rules so that the derived ID is the intended one. Example: a View
  named "What we need from you" became `WhatWeNeedFromYou`.
- Names that collide with platform rules get a numeric suffix: a Field named "Description" became
  `Description2`; a Case Status "Resolved-Rejected" became `Resolved-Rejected2`. Avoid platform
  names (Description, Name, Status, ID, Resolved-Completed, Resolved-Rejected) or expect the suffix
  and read the returned ID before referencing it.

**Blueprint output**

- Imported Automations for steps are empty placeholders (no steps). Imported calculated-field
  Decisions return only their default. Imported Process decisions branch on placeholder Table
  Decisions. Treat all of them as unimplemented.
- Imported Case Status rules have rule ID `Pending-AutomatedAssessment` but name
  `Pending-Automated Assessment`; the case's status value follows the name. Logic and Insight
  filters on status must match both forms (or use "starts with").
- Imported access groups may store the role only in `PrivilegesSet` (older shape); edits upgrade
  them. Imported Access Roles may grant nothing on the generated Case Types.
- Blueprint puts every persona on the occasional-user portal by default.

**Fields and calculations**

- Paragraph text is Text displayed as TextArea. An attachment list is a list of the platform
  Attachment class. Help text and attachment categories are View settings, not Field settings.
- The Create Calculated Field workflow creates the Field and its Decision together; prefer it for
  calculated fields. A `\n` typed in its formula text is stored literally; use real line breaks.
- `Math Round` returns a Decimal; wrap it in `Math ToInteger` for an Integer output.

**Expressions (rule JSON)**

- Ternary: `TernaryGroup` with `Condition`, `TrueBranch`, `FalseBranch`. `and` / `or` are stored as
  expression groups of type `&&` / `||` (the text syntax stays `and` / `or`).
- Current user: `@DataPage:CurrentUser()` returns `ID`, `BusinessID`, `Name`, `AccessGroup`
  (`<Namespace>__<AccessGroupID>`), `AccessGroupID`, `PersonaID`.
- Case creator: `CreateUser` (User reference), `CreateUserID` (text), `CreateDateTime`.

**Access**

- An Access Condition's left side must be a scalar field (not a reference field) or a field of
  `CurrentUser()`; type checks (`isA`) are rejected. Use `CreateUserID == CurrentUser().ID` for
  "own records".
- Access Policies apply to every user of the class. "Claimants see their own claims; staff see all"
  needs two parallel Read policies: own-records, and staff (`CurrentUser().AccessGroup ==
  "<NS>__<StaffGroup>"`). Policies take effect after merge and publish, not in branch preview.

**Lifecycle and UI**

- Route a step to the person who created the case with Specific User routing on `CreateUser`.
- Change stage from a process with the platform Automation `ChangeToSpecifiedStage` (input
  `Stage`, a constant Stage reference with `ReferenceScope` = the Case Type).
- An Action has one Validation; to run two, create a Validation that calls both.
- A Case Type has one Full Object Display for every persona. For persona-specific claim pages, use
  tab `VisibilityCondition`, which is a plain rule reference to a Boolean Decision (not a call
  expression), and keep sensitive fields out of the header summary fields.
- There is no Case Type setting for a confirmation View after the Create stage: route that to Studio.
- **Portal `AvailableCaseToCreate` entries need `ReferenceScope`**; without it the whole build fails
  in portal generation with "null cannot be cast to non-null type java.util.HashMap".

**GenAI**

- Response text: `Primary@GenAIConnect:<Name>().Responses[1].Message.Content`.
- A JSON Transform deserializes into a class: create one shared result Data Type holding every key
  the connectors return (scores as Decimal so `0.85` parses), and let each Run Automation copy and
  clean values onto the case. Call it with call type JSONTransform and `ReferenceScope` = that class.
- Strip code fences from the response before parsing, and put error handlers on the connector call
  and the parse so a failed AI step adds to the failure count instead of stopping the case.

**Insights and Theme**

- Status filters on imported statuses: use "starts with" (see Blueprint output above).
- Prefer stored fields over calculated fields in Insight columns.
- Single-value Insights need the full settings block (legend, axes, tooltip, grid, pagination);
  copy an existing single-value Insight's settings.
- Theme authoring exposes brand, palette, button, link, card and font families from the built-in
  list. Status colours, header application name and footer text are not exposed: route to Studio.

## 12.4 BYOA build practice that worked

- Take a local snapshot of the branch's own rules (filtered by namespace) before building; it makes
  reconciliation and later bisecting cheap.
- Run a build after each large group (data and logic; lifecycle; UI), not only at the end. When a
  build fails with no rule named, revert the latest group to its snapshot and re-apply its parts one
  at a time.
- Keep the AI Assistant task list (Plan and Build) to one task per app-file area, ending with the
  single preview build task.


===============================================================================
FILE: assets/templates/app-file.template.md
===============================================================================
<!--
TEMPLATE for every app/NN-<topic>.md file except 00-index and 98-source-inventory (which have their own templates). Copy everything below this comment.
Item IDs are <PREFIX>-<two or more digits>, for example GEN-01, and are unique across all app files.
Item ID prefixes, by file: FND (01) · DM (02, including relationship cards) · ACC and CFG (03) · INT (04) · DEC, VLD, AUT and FUN (05) · GEN (06) · AGT and TL (07) · LC (08) · UI (09) · JOB, NTF and DOC (10) · TST (11) · REL (12) · GAP, EXC and Q (99).
Conditions (visibility, gating, "is X true") are Boolean Decisions with DEC- IDs named Is…/Has…/Can…. When rules are deprecated: never create WHN- items.

BUILD FIELDS (references/10-build-prompts.md):
- Every item except GAP-, EXC- and Q- has a Build route, and either a Build prompt (Assistant routes) or Studio steps (Studio only).
- The Build prompt is the full, self-contained specification: the AI Assistant cannot read this file. Do not repeat its detail elsewhere in the item.
- When references/10 says to split an item (more than about five rules, or a GenAI Connector with more than three output keys), write "Build prompt 1" and "Build prompt 2", run in that order.
- Items that come from an S-FN item also have a Source mapping (references/09-code-construct-mapping.md §9.2): one row per argument, local, attribute, constant or return value the rule uses.

For app/01-foundation-validation.md:
A checklist built from blueprint.md: each Case Type with its stages and steps, each Data Object with its fields, and each Persona with its access, channels and work queues. Mark each one "present after import", "differs" or "missing". For every difference, state the fix: either regenerate in Blueprint and re-import, or patch in Launchpad Studio.
Use FND- items, one per Case Type, Data Object and Persona, with a checklist table (Element | Expected (from blueprint.md) | Present after import / Differs / Missing | Fix). Build route: AI Assistant in Ask mode. Instead of a Build prompt, give a Check prompt: "List the stages, processes, steps and step types of Case Type <X>, and its fields with type and records. Compare with this expected list and report differences only: <expected list>." Also record, per FND- item, the field IDs the import generated when they differ from the display names; later prompts use display names.

For app/12-release-checklist.md (REL- items, Launchpad setup):
REL-01 build and preview validation on the branch; REL-02 access review (each Persona has Read on every Case Type and Data Type its Views, Data Pages, Decisions, Tools and Agents read, and Create/Update where it acts); REL-03 run every unit test and the TST- scenarios in preview; REL-04 Configuration Setting values and Authentication Profile secrets entered for each environment (names only); REL-05 merge the branch to main; REL-06 Subscriber set-up if the app is sold to subscribers (launchpad-subscriber-management). Each with a Build route and a prompt or Studio steps.

Card formats: GEN (references/04 and references/10 §10.5), AGT and TL (references/04 and references/10 §10.6), UI (references/05), relationship cards DM (references/08 §8.7.5).

Owner and location: split at "›". Each segment must be an exact name from blueprint.md (Case Type, stage, process, step, Data Object, Persona, landing page), or contain one of: Rules Library, landing page, Portal, UX tab, Automation, Data Page, Launchpad setup. Do not invent other segment names.

Formats for app/99 items (instead of the generic item fields):

### EXC-<NN>: <Name>
- **Category:** <Authentication | API exposure | Infrastructure | Front-end plumbing | Multi-tenancy plumbing | Secrets | Platform-handled AI concern | Technical plumbing in code> (references/06, references/09 §9.2 rule 10)
- **What the source does:** <one or two lines>
- **Launchpad replacement:** <what provides it instead, or "not needed">
- **Source evidence:** <S- IDs and path:lines>

### GAP-<NN>: <Name>
- **What is missing or changed:** <…>
- **Impact:** <who or what is affected>
- **Proposal:** <what to do; mark Proposed items>
- **Source evidence:** <S- IDs, or "no source">

### Q-<NN>: <Question>
- **Options:** <A … / B …> · **Recommendation:** <A or B, and why>
- **Blocks:** <item IDs that cannot be finished until answered, or none>
- **Source evidence:** <S- IDs>
-->

# <NN>: <Area>

| | |
|---|---|
| Launchpad area | <e.g., GenAI Connectors> |
| Depends on | <IDs / blueprint sections> |
| Not created by the Blueprint import because | <one line> |
| Build routes in this file | <AI Assistant / BYOA agent: n items · Studio only: n items> |

## Work package prompt

Paste in the AI Assistant's **Plan** mode on your development branch (BYOA agents: use it as the task list).

```text
Plan the following work for <Application Name>, Case Type or area <…>, in this order. These rules are not created by the Blueprint import.
1. <ID> <Name>: <one-line outcome>
2. …
Draft a plan with one task per item, in this order, plus a final build and preview validation task. Do not build anything yet. After I approve, I will paste each item's detailed prompt in Build mode.
```

## Items

### <ID>: <Name>
- **Launchpad rule(s):** <type(s)>
- **Owner and location:** <Case Type / Data Type> › <stage › process › step | Rules Library category | landing page>
- **Build route:** <AI Assistant (Build mode) and BYOA agent | Assistant, then check in Studio | Studio only> · **Skills (BYOA):** <skill IDs from references/10 §10.3>
- **Depends on:** <IDs>
- **Fields used:** <exact names> (new fields: <DM- IDs>)
- **Source mapping:** (only for items from S-FN items; otherwise omit)

| Source | Kind | Launchpad element | Name |
|---|---|---|---|
| <argument / local / attribute / constant / config / return> | <…> | <Primary / Field / Platform field / Input parameter / Local variable / Output / Configuration Setting / Literal / Not modelled> | <exact Launchpad name> |

- **Build prompt:**

```text
Goal: …
Context: …
Prerequisites (must already exist; if any is missing, stop and tell me): …
Create or change, in this order:
1. …
Wire it: …
Rules: Use the exact names above. Do not rename or recreate fields, stages or steps from the Blueprint import. Do not create any rule not listed here. …
Done when: …
```

- **Acceptance criteria:** Given … When … Then …
- **Source evidence:** `<path>:<lines>` (<symbol>), Evidenced or Inferred
- **Open questions:** <Q- IDs, or none>

<!-- For Studio-only items, replace "Build prompt" with:
- **Studio steps:**
  1. <Designer or Rules Library path> › …
  2. …
  Done when: …
-->


===============================================================================
FILE: assets/templates/app-index.template.md
===============================================================================
<!--
TEMPLATE for app/00-index.md. Copy everything below this comment and fill it in. List every file from the output contract in the Files table, including 98-source-inventory.md and 99-gaps-exclusions-questions.md; mark omitted files "none found".
The Build tracker lists every item except GAP-, EXC- and Q-, in build order (the order of the Build order section, then the dependency graph). Status starts as "[ ]" for every row.
-->

# Build index: <Application Name>

> Built against Launchpad product skills <fingerprint> (<newest file date>, <skill count> skills, from <source>), or "not synced: prompts follow the converter's bundled references; verify in Launchpad Studio".

## How to use
1. Before importing, check Blueprint's preview against `blueprint.md` §3–§5 and remove extras. Import the Blueprint into a development branch (never `main`), run **FND-00 Reconcile the import** (it writes `00a-reconciliation-<branch>.md` if the import differs), then complete `01-foundation-validation.md`.
2. Work through the Build tracker below, top to bottom. Every item ID is unique; dependencies refer to item IDs. An item is ready when everything in its **Depends on** line is done.
3. Each item has a **Build route**: an AI Assistant / BYOA prompt, or Studio steps for work only a person can do in Studio.
4. Tick the tracker as items pass their **Done when** checks. Finish with `12-release-checklist.md`.

## Build with the Launchpad AI Assistant
1. In Launchpad Studio, select the development branch. Open the AI Assistant.
2. Paste the **Session preamble** below once per conversation.
3. For each app file, paste its **Work package prompt** in **Plan** mode, review the plan, approve it.
4. Switch to **Build** mode. Paste each item's **Build prompt**, in order, one at a time. Review the result against **Done when** before the next one.
5. Do the **Studio steps** items yourself in Studio when the tracker reaches them.
6. Use **Ask** mode for questions; it changes nothing.

## Build with a BYOA agent (MCP-connected coding agent)
1. Connect the agent to this Launchpad environment's authoring MCP server (setup skill `launchpad-byoa-mcp`). Install the Launchpad skills from that server's skills archive, so they match this environment's version; the public repository github.com/pegasystems/pega-launchpad-agent-skills is the fallback.
2. Give the agent this folder and the instruction below. It runs the same prompts; the **Skills** line of each item tells it which skills to load first.

```text
Read app/00-index.md, then the Session preamble. First refresh the Launchpad skills from the connected Launchpad MCP server's skills archive. If its fingerprint (first 16 characters of the archive's SHA-256) differs from the "Built against" line, tell me before building: the converter should be re-run from phase 3. Then work through the Build tracker in order on branch <branch name>, starting with FND-00: compare the imported model with blueprint.md (filter rule listings by this application's namespace; they also return platform rules), and if it differs, propose a reconciliation map, wait for my approval, write it to app/00a-reconciliation-<branch>.md and read every later item through it. For each item: read its item in the named app file; load the skills on its Build route line; confirm every rule and field in its Prerequisites exists (or is mapped in 00a), and stop if one is missing; run its Build prompt; check its Done when; tick the tracker row. Name new rules so their derived rule IDs are the intended ones, and read back the returned ID before referencing a new rule. Build the branch after each large group of items, not only at the end. Skip items routed "Studio only" and list them for me. Never work on main. Do not create rules that no item asks for.
```

## Session preamble

```text
I am rebuilding an existing application, <Application Name>, on Launchpad. The Blueprint has been imported on this branch. Conventions for everything I ask in this conversation:
- Case Types: <list>. Data Types: <list>. Personas: <list>. Use these names and the field names exactly; never rename or recreate what the Blueprint import created. If app/00a-reconciliation-<branch>.md exists, it maps these names onto what the import created: use the mapped rules.
- Conditions are Boolean Decisions named Is…, Has… or Can…; never create When rules.
- Expressions use the Launchpad expression language: Primary.Field, and, or, ==, <>, isNone, "a when condition otherwise b", @AppSetting:Name(). Never &&, ||, or "== true".
- Automations have ten steps or fewer; capture a called rule's result with a Set step.
- GenAI Connectors take no parameters: prompts reference fields; responses are parsed by an Automation with a JSON Transform.
- All AI uses Launchpad GenAI Connectors and Agents only. Do not build sign-in, user registration or APIs: Launchpad provides them.
- Create only the rules I list, in the order I list them. If a prerequisite is missing, stop and tell me.
```

## Build order
Build dependencies first:
1. Data model refinements: Fields (including prompt input fields), Calculated fields, relationships, Data Types before the Case Types and records that refer to them.
2. Access: Work Queues, Access Roles, Access Conditions and Policies, Configuration Settings.
3. Integrations: Authentication Profiles, Integration Systems, REST Connectors, JSON Transforms, Data Connections, Queries, Data Pages.
4. Boolean Decisions (conditions), Decisions, Validations and Functions.
5. Automations that do not call AI.
6. GenAI Connectors, their JSON Transforms and their calling Automations.
7. Tools, then Agents.
8. Case lifecycle wiring: steps, routing, statuses, SLAs, optional actions, child cases.
9. Views, Full Object Display and case widgets.
10. Landing pages, Insights, Portals and Theme.
11. Schedulers, notifications, document templates; Event Triggers and Event Actions (Studio).
12. Tests (unit tests in Studio; scenario tests in preview).
13. Release checklist.
Teams that follow Pega's Blueprint Delivered stages (foundation; security and data integration; case and usability configuration; automation and integration) can take items in that order instead, because the generated steps run as placeholders until they are wired.

## Files

| File | Delivers | Items | Depends on |
|---|---|---|---|

## Build tracker

| Done | Item | Name | File | Route | Depends on |
|---|---|---|---|---|---|
| [ ] | <ID> | <Name> | <NN-file.md> | <Assistant / Assistant + check / Studio> | <IDs> |

## Dependency graph
<ordered list or a simple text graph of item IDs>

## Traceability matrix

| Source ID | Evidence | Target (blueprint section / app item / EXC / Q) | Status |
|---|---|---|---|

## Coverage
Inventory items: <n> · In blueprint: <n> · In app files: <n> · Excluded: <n> · Open questions: <n> · Build prompts: <n> · Studio-only items: <n>

<!--
Coverage definitions (counts may overlap; they need not add up):
- Inventory items: number of S- IDs in 98-source-inventory.md.
- In blueprint: S- IDs whose traceability target includes a blueprint.md section.
- In app files: S- IDs targeted by at least one app item other than EXC-.
- Excluded: S- IDs whose target is an EXC- item.
- Open questions: number of Q- items in app/99.
- Build prompts: items with a Build prompt or Check prompt. Studio-only items: items with Studio steps.
-->


===============================================================================
FILE: assets/templates/blueprint.template.md
===============================================================================
<!--
TEMPLATE for blueprint.md. Copy everything below this comment, replace every <…>, and delete this comment.

WRITING RULES

- Use business language. No code identifiers, file paths, endpoints, tables, JSON, frameworks or vendor names.
- Use singular Title Case nouns for Case Types, Data Objects and fields, and one verb phrase per step.
- State the scope explicitly, so that Blueprint does not invent or merge items.
- Stay focused on what Blueprint models: workflows, data, Personas, channels, integrations and AI steps. Detail belongs in the app files. Aim for roughly 1,500–4,000 words.
- Use Blueprint's own field types: Text, Boolean, Currency, DateTime, Date, Decimal, Email, Integer, Percentage, Phone, Time and URL, plus Attachment, User Reference, Embedded fields and Case or Data references. Write long text and locations as Text with a note; app/02 changes their type after import.
- Describe relationships in words ("refers to", "holds", "a copy taken at"), never as keys or tables. Embedded groups go one level deep (references/08-data-relationships.md §8.7.4).
- Leave platform fields out of the data model: created and updated date and user, case ID, status, name, description, urgency and resolution data already exist on every record (references/03 §8.2.1). Never list a field called Name, Description or Status; give a business-specific field a distinct name (for example "Incident Description").
-->

# <Application Name>: Blueprint input

> Input for Pega Launchpad Blueprint. Copy sections 1 and 2 into "Application purpose" and "Functional description", then upload this file as a supporting asset.

## 1. Application purpose
<1–2 sentences: the problem solved and the outcome. No features, no technology.>

## 2. Functional description
<120–250 words: main capabilities, processes, users, decisions and information. End with one sentence that fixes the scope by name, for example: "The application has exactly <N> case type(s), <names>; <M> data object(s), <names or "no data objects">; and <K> personas, <names>." Blueprint reads this field first and does not reliably honour section 3 alone (references/12 §12.1).>

## 3. Business context and scope
- Industry: <…> · Sub-industry: <…> · Department/function: <…>
- Country/region: <…> · Language: <…>
- Scope: exactly <N> Case Types, <M> Data Objects and <K> Personas, as listed below. Do not add or merge others.
- Do not create: <adjacent processes, objects, personas, stages and integrations that Blueprint is likely to add for this industry but that the source does not have>.
- Out of scope: user sign-in and identity (provided by Launchpad), exposing APIs (provided by Launchpad), technical infrastructure.

## 4. Personas

| Persona | Type (employee, customer, partner) | Description | Channels | Works on |
|---|---|---|---|---|
| <Persona> | <…> | <…> | <e.g., web portal (power user), mobile, web self-service, conversational self-service, email> | <Case Types / Data Objects and actions> |

### 4.1 Access by persona

| Persona | Case Type / Data Object | Create | View | Update | Approve | Notes (e.g., "own records only") |
|---|---|---|---|---|---|---|

### 4.2 Work queues

| Work queue | Members (Persona) | Receives |
|---|---|---|

## 5. Case Types

### 5.1 <Case Type name>
- Description: <…>
- Started by: <Persona/channel, or automatically when …>
- Case creation fields: <all fields captured in the Create stage, across all its steps>
- Statuses: <status set by each stage>; resolution statuses: <one per end state, for example Resolved-Approved, Resolved-Rejected>
- Parent/child cases: <…>
- Attachment categories: <…>
- Release: <MLP 1 / later> (optional)

#### Lifecycle

| # | Stage (type) | Process | Step | Step type | Performed by | Purpose |
|---|---|---|---|---|---|---|
| 1 | Create (create) | <…> | <…> | Collect information | <Persona> | <…> |
| 2 | <Stage> (primary) | <…> | <…> | AI step | System | <what the AI produces> |
| 3 | <Stage> (primary) | <…> | <…> | Approval | <Persona / work queue> | <…> |
| A1 | <Rejected> (alternate) | <…> | <…> | Send notification | System | <…> |

Step types: Collect information · Approval · Automation · AI step · Agent step · Decision · Send notification · Create child case · Wait. Use the closest type Blueprint offers.

- Decisions (business terms): <If … then …>
- Service levels: <step or stage: goal, deadline, escalation>
- Notifications: <who is told what, and when>
- Key business rules: <plain-language list; detail lives in the app files>

#### Data model

| Field | Type | Records | Required | Primary | Description / allowed values |
|---|---|---|---|---|---|
| <Field> | <Text, Boolean, Currency, DateTime, Date, Decimal, Email, Integer, Percentage, Phone, Time, URL, Picklist, Calculated, Attachment, User Reference, Reference → <Data Object or Case Type>, Embedded → <group>> | <Single or Multiple (Reference, Embedded, Attachment)> | <Y/N> | <Y/N> | <…> |

#### Embedded groups

**<Group name>** (<Single or Multiple>; part of this case: <why no other record needs it>)

| Field | Type | Required | Description |
|---|---|---|---|

#### Relationships
- Each <Case Type> refers to <one / several> <Data Object> (<chosen from existing records by …>).
- Each <Case Type> holds <one / several> <group> (<entered by …>; part of the case).
- <Snapshot name>: a copy of the <Data Object> details taken at <step>; it does not change afterwards.
- Related cases: <Case Type> (<why they are linked>).

## 6. Data Objects

### 6.1 <Data Object name>
- Description: <…>
- System of record: <Launchpad | external system name>
- Used by: <Case Types>

| Field | Type | Records | Required | Primary | Description |
|---|---|---|---|---|---|

Embedded groups and relationships: same format as in 5.1.

## 7. Integrations (external systems of record)

| System | Purpose | Data Objects | Read / Create / Update | Notes |
|---|---|---|---|---|

## 8. AI in the workflow

| Where (Case Type › Stage › Step) | What the AI does | Inputs | Outputs | Human check |
|---|---|---|---|---|

Assistants:

| Assistant | Helps (Personas) | Appears in | Can do |
|---|---|---|---|

## 9. Reports and insights
- <Name>: <measure> by <dimension>, for <Persona>

## 10. Glossary

| Term | Meaning |
|---|---|


===============================================================================
FILE: assets/templates/inventory.template.md
===============================================================================
<!--
TEMPLATE for app/98-source-inventory.md. Copy everything below this comment.
Fill it in during phases 1–3, one module at a time. Keep every table, even if empty ("none found").
ID format: S-<PREFIX>-<NN>. Evidence format: path:start-end (Symbol). Basis: Evidenced or Inferred.
Leave Decision, Target and Rule as "—" in phase 2; phase 3 fills them in, in one pass. In the Variable register, leave Launchpad element, Target and Rule (9.2) as "—" in phase 2.
Rule (8.7.2) is a number 1–7, or U for links to users (references/08 §8.7.2).
Record the skill's metadata.version in Run state.
-->

# Source inventory: <Application Name>

## Run state
- Repository: <path> · Output folder: <path> · Skill version: <metadata.version>
- Interface: read <yes/no> · write <yes/no> · view images <yes/no> · ask the user <yes/no>
- Phase: <0–7> · Modules done: <list> · Modules remaining: <list>
- Screenshots: <n> supplied by the user (<location>) · <n> found in the repository (<folder>) · viewed: <yes / file names only / none available>
- Build routes requested: <AI Assistant / BYOA agent / both (default)> · Development branch name: <name, or "to be chosen">
- Logic units: <n> S-FN items · Variable register rows: <n>
- Product skills: <synced / unchanged since last run / not synced> · Source: <MCP server and environment | local path | repository | installed copies> · Fingerprint: <first 16 characters of SHA-256> · Skills: <n> · Newest file date: <date> · Added: <names> · Updated: <names> · Local only: <names>

### Product deltas

| Fact | Bundled reference says | Product skill says | Product file |
|---|---|---|---|
| <none, or one row per difference> | | | |

| Screenshot | Shows (screen, role) | S-UI / S-EXC |
|---|---|---|
| <file name> | <…> | <S-UI-01> |

## Assumptions

| ID | Assumption | Why | Affects |
|---|---|---|---|
| A-01 | <…> | <…> | <blueprint section / app file> |

## S-ENT: Entities, tables and types

| ID | Finding | Evidence | Basis | Rule (8.7.2) | Decision | Target |
|---|---|---|---|---|---|---|

## S-REL: Relationships

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## Relationship register

| S-REL | From | To | Source form | Records | Delete behaviour | Evidence | Rule (8.7.2) | Decision | Owning side | Reason |
|---|---|---|---|---|---|---|---|---|---|---|

Source form is one of: foreign key, join table, owned collection, JSON, self-reference or polymorphic link.

## S-WF: Lifecycles, status flows, state machines, pipelines

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-ACT: User or system actions

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-RULE: Validations, calculations, decisions, thresholds, eligibility

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-FN: Functions and methods with business logic

One row per function, method, handler or pipeline step that holds business logic, orchestration, an AI call or an integration call (not getters, plumbing or framework glue). references/09-code-construct-mapping.md.

| ID | Function (signature, in words) | Called from | Arguments | Locals | Returns | Side effects (fields written, records created, calls made) | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|---|---|---|---|---|

## Variable register

One row per argument, local, attribute, module-level variable, constant, configuration value and return value used by an S-FN item. Launchpad element is one of: Primary · Field · Input parameter · Output · Local variable · Configuration Setting · Literal in rule · Authentication Profile · Current user · Platform field (references/03 §8.2.1) · Not modelled (references/09 §9.2; Rule is the §9.2 rule number).

| S-FN | Name in code | Kind | Type | Lifetime | Read / written by | Launchpad element | Target (exact name) | Rule (9.2) |
|---|---|---|---|---|---|---|---|---|

## S-AI: LLM usage

| ID | Call site and purpose | Prompt summary | Output schema | Model settings | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|---|---|---|

## S-INT: External systems

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-UI: Screens and significant components

| ID | Screen (route) | Screenshot(s) | Personas | Purpose | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|---|---|---|

## S-JOB: Scheduled, background or event-driven work

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-NTF: Notifications and generated documents

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-ROLE: Roles, permissions, ownership rules

| ID | Finding | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-CFG: Settings, feature flags, per-tenant configuration

| ID | Finding (names only, never values) | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-TST: Tests and fixtures worth turning into scenarios

| ID | Scenario and expected result | Evidence | Basis | Decision | Target |
|---|---|---|---|---|---|

## S-EXC: Authentication, API exposure, infrastructure

| ID | Finding | Category (references/06) | Evidence | Basis | Target |
|---|---|---|---|---|---|

## Counts
S-ENT <n> · S-REL <n> · S-WF <n> · S-ACT <n> · S-RULE <n> · S-FN <n> · S-AI <n> · S-INT <n> · S-UI <n> · S-JOB <n> · S-NTF <n> · S-ROLE <n> · S-CFG <n> · S-TST <n> · S-EXC <n>
