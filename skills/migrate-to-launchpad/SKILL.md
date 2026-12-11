---
name: migrate-to-launchpad
description: "Converts an existing application repository (any language or framework), plus screenshots of its screens, into Pega Launchpad build inputs: one Blueprint-ready blueprint.md (case types, stages and steps, data objects, personas, integrations, AI steps) and an app/ folder of numbered build files for everything a Blueprint import does not create. Each app item carries a ready-to-paste prompt for the Launchpad AI Assistant or an MCP-connected coding agent (BYOA), or Studio steps, and maps the source code's variables, arguments, locals, loops and LLM calls to Launchpad Fields, parameters, local variables, Automations, Decisions and GenAI Connectors. Use when asked to migrate, convert, re-platform or rebuild an app or codebase on Pega Launchpad, to write a Launchpad Blueprint document from source code, or to plan or prompt Launchpad development after a Blueprint import. Excludes authentication and API exposure, which Launchpad provides out of the box."
license: Proprietary
compatibility: "Any agent that supports Agent Skills (SKILL.md); in other tools paste portable/migrate-to-launchpad.prompt.md. Needs read access to the source repository and write access to an output folder. Optional: a connected Launchpad MCP server to sync the product's skills, and Python 3 for scripts/sync_product_skills.py."
metadata:
  version: "0.5.1"
  last-verified: "2026-12-11"
---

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
