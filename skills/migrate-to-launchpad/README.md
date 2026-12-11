# Migrate to Launchpad

The `migrate-to-launchpad` skill (also called the Launchpad Blueprint Converter) reads an existing
application repository, written in any language or framework, along with screenshots of its
screens. It produces what you need to rebuild that application on Pega Launchpad:

| Output | Used for |
|---|---|
| `blueprint.md` | Creating the Launchpad Blueprint: paste sections 1 and 2, then upload the file as a supporting asset |
| `app/` folder of numbered Markdown files | Finishing the app after the Blueprint import: every item has a ready-to-paste **Build prompt** for the Launchpad AI Assistant or a BYOA agent, or **Studio steps** for work only a person can do in Studio |

The two outputs are used in order. First, create and import the Blueprint from `blueprint.md`.
Then work through `app/` to build everything the Blueprint import does not create.

Authentication and API exposure are left out because Launchpad provides both. Every LLM call, from
any vendor or framework, becomes a Launchpad GenAI Connector or an Agent with Tools.

For the full instructions the assistant follows, see [SKILL.md](SKILL.md).

## What you need

- An AI coding assistant that supports Agent Skills, for example OpenCode, Claude Code, GitHub
  Copilot, Cursor, Codex or Kiro. For tools without skill support, use the portable prompt (see
  [Install](#install)).
- Read access to the source repository, and write access to an output folder.
- Screenshots of the source application's screens. These are recommended but optional.
- Optional: a connected Launchpad MCP server, used to sync the product's skills. For setup, see
  [launchpad-byoa-mcp-initial-setup](../launchpad-byoa-mcp-initial-setup/SKILL.md).
- Optional: Python 3, used only by `scripts/sync_product_skills.py`.

## How it works

The skill runs in two passes. **Pass 1** reads the source code and screenshots and records every
finding in a source inventory. **Pass 2** writes `blueprint.md` and the build files **from that
inventory**, not from the raw code. Because every phase updates a **Run state** block in the
inventory, an interrupted run can resume where it stopped.

```text
 Source repository ──┐
                     ├─► Phase 1  Reconnaissance ─► Phase 2  Inventory ─► Phase 3  Design decisions
 Screenshots ────────┘                               (app/98-source-        (each finding → Case Type,
                                                      inventory.md)          Data Object, rule, View,
                                                                             exclusion …)
                                                                                   │
           ┌───────────────────────────────────────────────────────────────────────┘
           ▼
 Phase 4  blueprint.md ─► Phase 5  app/ build files ─► Phase 6  Verify ─► Phase 7  Report
```

| Phase | What happens |
|---|---|
| 0. Set up | Confirms the repository and output folder (default `launchpad-conversion/` at the repository root). Asks one round of questions, which always includes the screenshot request. Searches the repository for screenshots. Creates `app/98-source-inventory.md`. Syncs the Launchpad product skills when an MCP server is connected. |
| 1. Reconnaissance | Identifies the stack. Reads docs, manifests, data layer, business logic, API layer (for analysis only), AI layer, integrations, jobs, UI, tests and configuration names, in that order. Looks at every screenshot. |
| 2. Inventory | Records each finding as a source item with an ID (`S-ENT-01`, `S-FN-03`, `S-UI-07` …), evidence (`path:lines (Symbol)`) and a basis (Evidenced or Inferred). Logic units go into the S-FN table, and their arguments, locals, constants and return values go into a Variable register. |
| 3. Design decisions | Fills in a Launchpad target for every inventory row: Case Type, Data Object, Reference or Embedded Data, Persona, step, Decision, Automation, GenAI Connector, Agent, View or exclusion. Each code value gets a scope decision: Field, Input parameter, Local variable, Output or Configuration Setting. |
| 4. `blueprint.md` | Writes the Blueprint input in business language only, with exact scope counts and a "Do not create" list. |
| 5. `app/` files | Writes only what the import does not create. Each item has an ID, a Build route, a self-contained Build prompt or Studio steps, and acceptance criteria. `00-index.md` is written last. |
| 6. Verify | Works through the quality gates and mechanical checks in `references/07-quality-checklist.md`. Fixes failures, or records them as GAP- or Q- items. Completes the traceability matrix and the Coverage line. |
| 7. Report | Reports counts, screenshot coverage, product skills status, main gaps and questions, exclusions, and next steps. |

## How screenshots are used

Screenshots show what users see, and code shows what the system does. The skill uses both.

**Where it gets them**

1. **It asks.** The one question round always includes a request for one screenshot per page,
   form step, dashboard, dialog and chat window, for each role (for example customer and staff
   views). You can give a folder path or attach images. Use test data only.
2. **It searches the repository** for folders named `screenshots`, `screens`, `images` or `assets`
   under the docs, and for image files referenced from the README.
3. **If there are none**, the UI is mapped from code only and the missing screenshots are recorded
   as a GAP- item. Unattended runs do not wait for an answer. They use whatever is in the
   repository.

**What it reads from each screenshot**

The screen it shows, the role, the visible fields with their order and labels, actions (buttons and
links), tables and columns, charts, status labels and messages, and branding (colours and logo).

**Where that information ends up**

| Stage | Use |
|---|---|
| `app/98-source-inventory.md` | Every screenshot appears in at least one `S-UI` row in its Screenshot(s) column, or in an `S-EXC` row for excluded screens such as sign-in. |
| `app/09-ui-views-landing-pages-portals.md` | One **screen correlation card** (UI- item) per source screen. It maps the screen to a View, landing page or Portal, and to its Case Type or Data Type, step and fields. The card names its screenshot(s), and the Build prompt takes field order, labels, columns, actions and status wording from them. The AI Assistant cannot see images, so the prompt spells all of this out. |
| Theme item in `app/09` | Branding seen in screenshots becomes a Theme item. Logo files are uploaded in Studio. |

Where a screenshot and the code disagree, both are recorded and the item is marked Inferred.
Screenshots are referenced by file name only. They are never copied into the outputs, and personal
data visible in them is never transcribed.

## What it generates

The output folder contains exactly one `blueprint.md` and one `app/` folder, and nothing else:

```text
launchpad-conversion/                        # default output folder (configurable)
├── blueprint.md                             # Blueprint input, in business language only
└── app/
    ├── 00-index.md                          # how to build, session preamble, build tracker, dependency graph, traceability, coverage
    ├── 00a-reconciliation-<branch>.md       # written by the BUILDER at FND-00, not by the skill
    ├── 01-foundation-validation.md          # FND-00 reconcile the import, then FND- checks against blueprint.md
    ├── 02-data-model-and-records.md         # DM-   fields, calculated fields, relationship cards, Data Pages, seed data
    ├── 03-access-personas-configuration.md  # ACC-, CFG-   Access Roles, Conditions, Policies, Work Queues, Configuration Settings
    ├── 04-integrations.md                   # INT-  authentication profiles, REST connectors, JSON Transforms, external Data Pages, email
    ├── 05-business-rules.md                 # DEC-, VLD-, AUT-, FUN-   Decisions, Boolean Decisions, Validations, Automations, Functions
    ├── 06-genai-connectors.md               # GEN-  one card per LLM task (connector, JSON Transform, calling Automation)
    ├── 07-agents-and-tools.md               # AGT-, TL-   Agents and their Tools
    ├── 08-case-<case-type>.md               # LC-   one file per Case Type: lifecycle wiring, routing, statuses, SLAs, child cases
    ├── 09-ui-views-landing-pages-portals.md # UI-   screen correlation cards, landing pages, Insights, Portals, Theme
    ├── 10-jobs-events-notifications.md      # JOB-, NTF-, DOC-   schedulers, notifications, document templates, Event Triggers
    ├── 11-test-scenarios.md                 # TST-  unit tests (Studio steps) and preview scenarios
    ├── 12-release-checklist.md              # REL-  build and preview, access review, tests, settings, merge, subscribers
    ├── 98-source-inventory.md               # source inventory, S-FN table, variable register, relationship register, run state
    └── 99-gaps-exclusions-questions.md      # GAP-, EXC-, Q-   gaps, exclusions and open questions
```

- Files 00, 01, 12, 98 and 99 are always written. Any other file that would be empty is omitted
  and marked "none found" in `00-index.md`.
- Files longer than about 600 lines are split, for example `06a-…` and `06b-…`.
- `<case-type>` is the Case Type name in lower case with hyphens, for example
  `08-case-loan-application.md`.
- Item IDs (`<PREFIX>-<NN>`) are unique across all files.
- Re-running the skill overwrites its outputs, so keep manual notes in a separate file.

### `blueprint.md` structure

Generated from `assets/templates/blueprint.template.md`. It uses business language only, with no
code identifiers, file paths, endpoints, table names or vendor names. Aim for about 1,500 to 4,000
words.

| Section | Contents |
|---|---|
| 1. Application purpose | One or two sentences: the problem solved and the outcome. Paste this into Blueprint. |
| 2. Functional description | 120 to 250 words. It ends with one sentence that names the exact Case Types, Data Objects and Personas. Paste this into Blueprint. |
| 3. Business context and scope | Industry, department, region and language. Exact scope counts, a **Do not create** list, and the out-of-scope items. |
| 4. Personas | Each Persona, plus 4.1 Access by persona and 4.2 Work queues. |
| 5. Case Types | One subsection per Case Type: lifecycle (stages, processes, steps), data model, embedded groups and relationships. |
| 6. Data Objects | One subsection per Data Object, with its fields and relationships. |
| 7. Integrations | External systems of record. |
| 8. AI in the workflow | Where GenAI Connectors and Agents sit in the process. |
| 9. Reports and insights | Dashboards and measures. |
| 10. Glossary | Every name, defined once and reused exactly in all app files. |

### `app/` file structure

Each build file (01 to 12) follows `assets/templates/app-file.template.md`:

```text
# <NN>: <Area>
  Header table      Launchpad area · Depends on · Why the import does not create it · Build routes
  Work package prompt   paste in AI Assistant Plan mode (BYOA agents use it as the task list)
  Items
    ### <ID>: <Name>
    - Launchpad rule(s)       rule type(s)
    - Owner and location      Case Type / Data Type › stage › process › step, Rules Library, landing page
    - Build route             AI Assistant and BYOA | Assistant, then check in Studio | Studio only · Skills (BYOA)
    - Depends on              item IDs
    - Fields used             exact names (new fields point to DM- items)
    - Source mapping          code argument / local / constant / return → Launchpad Field, parameter, local, Output, setting
    - Build prompt            Goal · Context · Prerequisites · Create or change · Wire it · Rules · Done when
      (or Studio steps)
    - Acceptance criteria     Given … When … Then …
    - Source evidence         path:lines (Symbol), Evidenced or Inferred
    - Open questions          Q- IDs
```

`00-index.md` ties the files together. It contains:

- **How to use**, with separate instructions for the AI Assistant and for a BYOA agent.
- A **Session preamble** to paste once per Assistant conversation.
- The **Build order**, the **Files** table, and the **Build tracker**: every buildable item in
  order, with a checkbox.
- A **Dependency graph**, a **Traceability matrix** (each S- ID mapped to its blueprint section,
  app item or exclusion), and a **Coverage** line.

`98-source-inventory.md` is a reference, not a build step. It holds Run state, Assumptions, one
table per source category (S-ENT, S-REL, S-WF, S-ACT, S-RULE, S-FN, S-AI, S-INT, S-UI, S-JOB, S-NTF,
S-ROLE, S-CFG, S-TST, S-EXC), the Variable register, the Relationship register and the counts.

### Traceability

Every finding can be traced from source to target:

```text
source code / screenshot  ──►  S- ID in app/98  ──►  blueprint.md section  and/or  app item (DM-, DEC-, GEN-, UI- …)  or  EXC-
```

Nothing is dropped without a record. Anything that cannot be mapped becomes a GAP- or Q- item in
`app/99`.

## Install

Install the whole `skills/migrate-to-launchpad/` folder so the skill can find its `references/`,
`assets/` and `scripts/` folders. The folder name must stay `migrate-to-launchpad`, because it is
the skill ID.

With the skills CLI (requires Node.js):

```bash
npx skills add https://github.com/pegasystems/pega-launchpad-agent-skills --skill migrate-to-launchpad
```

Or copy the folder into your assistant's skills location, for example `.agents/skills/`,
`.claude/skills/`, `.github/skills/` or `~/.config/opencode/skills/`. See
[INSTALL.md](../../INSTALL.md#install-manually) for each assistant's location.

**Tools without skill support:** paste `portable/migrate-to-launchpad.prompt.md` into the chat. If
the tool cannot read files, the prompt asks you to paste the key source files and screenshots
instead, and returns each output file as a fenced block.

## Run

```text
Convert ./my-app to Pega Launchpad and write the outputs to ./launchpad-conversion. Screenshots are in ./my-app/docs/screenshots.
```

Or invoke the skill by name, for example `@migrate-to-launchpad` in OpenCode. Other prompts that
work well:

```text
Write a Launchpad Blueprint document for this repository.
```

```text
Re-platform the claims module of this monorepo on Pega Launchpad. Exclude the admin console.
```

## After a run

1. **In Blueprint:** paste sections 1 and 2 of `blueprint.md` into *Application purpose* and
   *Functional description*, and upload the file as a supporting asset. If `.md` is not accepted,
   convert it, for example with `pandoc blueprint.md -o blueprint.docx`.
2. **Check Blueprint's preview** against `blueprint.md` sections 3 to 5 (scope counts and the
   "Do not create" list). Remove anything extra before importing.
3. **Import** into Launchpad Studio on a development branch, never `main`.
4. **Build:** work through the Build tracker in `app/00-index.md`, starting with **FND-00 Reconcile
   the import** in `app/01-foundation-validation.md`.
   - **Launchpad AI Assistant:** paste the Session preamble, then each file's Work package prompt
     in Plan mode, approve the plan, and paste each item's Build prompt in Build mode.
   - **BYOA agent** (a coding agent connected to the Launchpad authoring MCP server): give it the
     BYOA instruction in `app/00-index.md`. Each item names the Launchpad skills to load first.
   - **Studio steps:** do these by hand when the tracker reaches them. They cover Event Triggers
     and Actions, unit tests, data records, logo uploads and custom UX components.
5. **Release:** finish with `app/12-release-checklist.md`, then merge.

## Product skills sync

Launchpad publishes its AI Assistant and BYOA skills with the product, and they change between
releases. In phase 0 the skill offers to refresh them from your Launchpad environment, so the Build
prompts match the version you will build in:

1. It finds the skills archive in the connected Launchpad MCP server's resources (for example
   `skills.zip`).
2. It saves the archive to disk. In OpenCode, the sandbox posts the archive to
   `scripts/sync_product_skills.py receive`, a one-time local listener. Other tools can save the
   resource directly, or you can supply a downloaded copy.
3. `scripts/sync_product_skills.py install` validates the archive, backs up and replaces changed
   skills next to this skill, and adds new ones. It never deletes local-only skills and never
   touches this skill.
4. Before design starts, the skill compares the facts the outputs depend on with the synced
   skills. Where they differ, the product skill wins and the difference is reported as a
   **Product delta**.
5. The outputs are stamped "Built against \<fingerprint\>".

If no MCP server is connected, the run uses the bundled references and says so. To run the script
by hand:

```bash
python3 scripts/sync_product_skills.py inspect --zip ~/Downloads/skills.zip
python3 scripts/sync_product_skills.py install --zip ~/Downloads/skills.zip --skills-root .agents/skills --dry-run
```

## Skill layout

```text
SKILL.md                     workflow, inputs, non-negotiable rules, output contract
README.md                    this file
references/
  01-repo-analysis-playbook.md       where to look in a repository, inventory format
  02-launchpad-concepts.md           Launchpad concepts, what the import creates, rule authoring facts
  03-mapping-rules.md                source constructs → Launchpad elements
  04-genai-mapping.md                LLM usage → GenAI Connectors, Agents and Tools
  05-ui-mapping.md                   screens and screenshots → Views, landing pages, Portals
  06-exclusions.md                   authentication, API exposure, infrastructure
  07-quality-checklist.md            quality gates and mechanical checks
  08-data-relationships.md           Reference, Embedded Data, child Case or Picklist decisions
  09-code-construct-mapping.md       variables, arguments, loops, branches → Fields, parameters, Automations
  10-build-prompts.md                Build routes, skills per rule type, prompt structure
  11-product-skills-sync.md          syncing Launchpad skills from the MCP server
  12-post-import-reconciliation.md   Blueprint scope control and FND-00 reconciliation
assets/templates/            blueprint, app index, app file and inventory templates
scripts/                     sync_product_skills.py (optional, Python 3 standard library only)
portable/                    single-file prompt for tools without skill support
```

## Update

- **Launchpad knowledge** is in `references/02-launchpad-concepts.md` and
  `references/10-build-prompts.md`. When a run reports Product deltas, add them to these files and
  update `metadata.last-verified` in `SKILL.md`.
- **Mapping rules** are in `references/03` to `09`, and **templates** are in `assets/templates/`.
  Keep the ID prefixes and headings stable, because the mechanical checks in `references/07` depend
  on them.
- After any change, bump `metadata.version` in `SKILL.md` and rebuild
  `portable/migrate-to-launchpad.prompt.md`. The portable prompt has a short header, then the
  `SKILL.md` body without its frontmatter, then each file in `references/` and `assets/templates/`
  in name order, each preceded by a separator and `FILE: <path>`.
- Keep `SKILL.md` under 500 lines and its wording tool-neutral.
