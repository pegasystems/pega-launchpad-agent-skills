# Migrate to Launchpad

Reads an existing application repository (any language or framework) plus screenshots of its screens, and produces everything needed to rebuild it on Pega Launchpad.

| Output | Purpose |
|---|---|
| `blueprint.md` | Input for Launchpad Blueprint (business language only) |
| `app/` | Numbered build files for what the Blueprint import does not create. Each item has a ready-to-paste prompt or Studio steps |

Authentication and API exposure are excluded, since Launchpad provides both. Every LLM call becomes a GenAI Connector or an Agent with Tools. Full instructions: [SKILL.md](SKILL.md).

![App in Python and App in Launchpad](../../screenshots/migrate-before-after.png)

## How it works

```mermaid
flowchart LR
    A[Repository] --> C
    B[Screenshots] --> C
    C[1. Recon] --> D[2. Inventory<br/>app/98]
    D --> E[3. Design<br/>decisions]
    E --> F[4. blueprint.md]
    E --> G[5. app/ files]
    F --> H[6. Verify]
    G --> H
    H --> I[7. Report]
```

Pass 1 (phases 1–3) writes a source inventory. Pass 2 (phases 4–5) writes the outputs **from the inventory**, not the raw code. Run state is saved in the inventory, so an interrupted run resumes where it stopped.

## Screenshots

| Step | What happens |
|---|---|
| Ask | Always requests one screenshot per page, form step, dashboard, dialog and chat window, per role. Use test data only |
| Find | Searches the repo (`screenshots/`, `screens/`, `images/`, `docs/`, README links) |
| Fallback | None found: maps UI from code only and records a `GAP-` item |
| Read | Fields, order, labels, buttons, tables, charts, status text, branding |
| Use | One screen correlation card (`UI-`) per screen in `app/09`; branding goes to a Theme item |

Screenshots are referenced by file name only, never copied. If a screenshot and the code disagree, both are recorded and the item is marked Inferred.

## Output structure

```text
launchpad-conversion/
├── blueprint.md
└── app/
    ├── 00-index.md        build tracker, session preamble, traceability
    ├── 01-foundation      FND-   reconcile import
    ├── 02-data-model      DM-    fields, relationships, Data Pages
    ├── 03-access          ACC- CFG-   roles, policies, settings
    ├── 04-integrations    INT-
    ├── 05-business-rules  DEC- VLD- AUT- FUN-
    ├── 06-genai           GEN-   one card per LLM task
    ├── 07-agents-tools    AGT- TL-
    ├── 08-case-<type>     LC-    one file per Case Type
    ├── 09-ui              UI-    views, landing pages, portals
    ├── 10-jobs-notices    JOB- NTF- DOC-
    ├── 11-tests           TST-
    ├── 12-release         REL-
    ├── 98-inventory       source inventory (reference only)
    └── 99-gaps            GAP- EXC- Q-
```

Files are named `NN-<topic>.md`. `00a-reconciliation-<branch>.md` is written later by the builder. Empty files are omitted, except 00, 01, 12, 98 and 99.

### `blueprint.md`

| # | Section |
|---|---|
| 1–2 | Purpose and functional description (paste into Blueprint) |
| 3 | Scope, exact counts, "Do not create" list |
| 4 | Personas, access, work queues |
| 5 | Case Types: lifecycle, data model, relationships |
| 6 | Data Objects |
| 7–9 | Integrations, AI steps, reports |
| 10 | Glossary (every name defined once) |

### Each app item

```text
ID: Name
├── Launchpad rule(s), Owner and location, Depends on, Fields used
├── Build route      AI Assistant / BYOA agent / Studio only
├── Build prompt     Goal · Context · Prerequisites · Create · Wire · Rules · Done when
│   (or Studio steps)
├── Acceptance criteria   Given / When / Then
└── Source evidence       path:lines, Evidenced or Inferred
```

Traceability: `source → S- ID (app/98) → blueprint section and/or app item, or EXC-`. Nothing is dropped without a record.

## Use

**Install** (keep the whole folder; the name is the skill ID):

```bash
npx skills add https://github.com/pegasystems/pega-launchpad-agent-skills --skill migrate-to-launchpad
```

Or copy it to your assistant's skills folder ([INSTALL.md](../../INSTALL.md#install-manually)). Without skill support, paste `portable/migrate-to-launchpad.prompt.md` into the chat.

**Run:**

```text
Convert ./my-app to Pega Launchpad. Output to ./launchpad-conversion. Screenshots are in ./my-app/docs/screenshots.
```

**After a run:**

1. In Blueprint, paste `blueprint.md` sections 1–2 and upload the file (convert to DOCX with `pandoc` if `.md` is rejected).
2. Compare Blueprint's preview with sections 3–5 and remove extras.
3. Import into a development branch, never `main`.
4. Follow the build tracker in `app/00-index.md`, starting with FND-00:
   - **AI Assistant:** paste the session preamble, then each work package in Plan mode, then each Build prompt in Build mode.
   - **BYOA agent:** give it the instruction in `app/00-index.md`.
   - **Studio steps:** do by hand (event triggers, unit tests, data records, logos, custom UX).
5. Finish with `app/12-release-checklist.md`, then merge.

## Product skills sync

At the start of a run, the skill can refresh Launchpad's published skills from your connected MCP server, so prompts match your environment's version. Where product skills differ from the bundled references, the product wins and the difference is reported as a **Product delta**. Outputs are stamped "Built against <fingerprint>". With no MCP server, bundled references are used.

Manual run (Python 3, standard library only):

```bash
python3 scripts/sync_product_skills.py inspect --zip skills.zip
python3 scripts/sync_product_skills.py install --zip skills.zip --skills-root .agents/skills --dry-run
```

## Skill layout

```text
migrate-to-launchpad/
├── SKILL.md       workflow and rules
├── README.md
├── references/    01–12: playbook, concepts, mapping, GenAI, UI, exclusions,
│                  checklist, relationships, code constructs, build prompts, sync, reconciliation
├── assets/templates/   blueprint, app index, app file, inventory
├── scripts/       sync_product_skills.py (optional)
└── portable/      single-file prompt
```

## Maintain

- Launchpad facts live in `references/02` and `references/10`. Fold in Product deltas and update `metadata.last-verified` in `SKILL.md`.
- Keep ID prefixes and template headings stable; `references/07` checks depend on them.
- After any change, bump `metadata.version` and rebuild the portable prompt (`SKILL.md` body, then `references/` and `assets/templates/` in name order, each preceded by `FILE: <path>`).
- Keep `SKILL.md` under 500 lines.
