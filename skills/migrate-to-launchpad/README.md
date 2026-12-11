# Launchpad Blueprint Converter

An Agent Skill that reads an existing application repository (any language or framework),
plus screenshots of its screens, and produces exactly two things for rebuilding it on Pega Launchpad:

| Output | Used for |
|---|---|
| `blueprint.md` | Creating the Launchpad Blueprint: paste sections 1 and 2, upload the file |
| `app/` folder of Markdown files | `00-index.md` how to build, session preamble, build tracker and traceability; `01`–`12` build files for everything the Blueprint import does not create, each item with a ready-to-paste **Build prompt** (or Studio steps); `98-source-inventory.md` source inventory and variable register; `99` gaps, exclusions and questions |

The skill always asks for screenshots of the application's screens (one per page, form step,
dashboard and dialog, per role). It also uses screenshots it finds in the repository. Screenshots
drive the screen-to-View correlation cards; they are referenced by file name, never copied.

Authentication and API exposure are excluded, because Launchpad provides them. Every
LLM call (any vendor, any framework) becomes a GenAI Connector or an Agent with Tools.

## How the app/ folder finishes the app

After the Blueprint import, the app is completed by running the `app/` items in the order of the
Build tracker in `app/00-index.md`:

- **Launchpad AI Assistant:** paste the session preamble, then each file's work-package prompt in
  Plan mode, approve, and paste each item's Build prompt in Build mode.
- **BYOA agent** (any coding agent connected to the Launchpad authoring MCP server with the
  Launchpad agent skills installed): give it the BYOA instruction in `app/00-index.md`. Each item
  names the Launchpad skills to load first.
- **Studio steps** for the few rule types assistants cannot create (Event Triggers and Actions,
  unit tests, data records, custom UX components).

The skill also converts the source code's logic, not just its features. Every function with
business logic is inventoried with its arguments, locals, attributes, constants and return values,
and each value gets a scope decision: state that outlives one run becomes a **Field**, arguments
become **Input parameters**, intermediate values become **Local variables**, results become
**Outputs**, tunable constants become **Configuration Settings**. Loops, branches, error handling and
library calls map to Automation steps, Decision Tables, Boolean Decisions, Functions and integration
rules (`references/09`). LLM calls follow one build pattern: prompt Fields, GenAI Connector, JSON
Transform, calling Automation (`references/10` §10.5).

## Install

**In one project.** Keep the folder at `.agents/skills/migrate-to-launchpad/`
in the repository. OpenCode and other tools that support Agent Skills read that location.

**For all projects.** Copy the folder to `~/.agents/skills/` or `~/.config/opencode/skills/`:

```bash
cp -R .agents/skills/migrate-to-launchpad ~/.agents/skills/
```

The folder name must stay `migrate-to-launchpad`; it is the skill ID.

**Tools without skill support.** Paste `portable/migrate-to-launchpad.prompt.md`
into the chat. If the tool cannot read files, the prompt asks you to paste the key source
files instead.

## Run

In OpenCode:

```text
@migrate-to-launchpad Convert ./my-app and write the outputs to ./launchpad-conversion
```

In other agents, ask for the conversion in plain words, for example "convert this repository
to Pega Launchpad". The skill's description triggers it.

The run has two passes. Pass 1 writes `app/98-source-inventory.md`; pass 2 writes `blueprint.md`
and the other `app/*.md` files from the inventory. An interrupted run resumes from the inventory's
Run state. The model then works through the written quality checklist in
`references/07-quality-checklist.md`. The conversion itself is text only, so it works in any agent
or chat and with any model; the product skills sync below is the only optional extra.

## Product skills sync (every run)

Launchpad publishes its AI Assistant / BYOA skills with the product, and they change between
releases. At the start of every run the skill asks to refresh them from your Launchpad environment,
so the Build prompts match the version you will build in:

1. It finds the skills archive in the connected Launchpad MCP server's resources (today
   `skills.zip`, about 75 skills).
2. It gets the archive onto disk. In OpenCode, the sandbox reads the MCP resource and posts it to
   `scripts/sync_product_skills.py receive`, a one-shot local listener; other hosts can save the
   resource directly, or you supply a downloaded copy or the public repository.
3. `scripts/sync_product_skills.py install` checks the archive (no absolute paths, `..` or links;
   every skill's name matches its folder), backs up and replaces changed skills next to this skill,
   adds new ones, never deletes local-only skills, and never touches this skill.
4. Before design starts, it compares about fifteen facts the outputs depend on (which rule types an
   assistant can create, GenAI Connector and Agent limits, expression syntax, and others) with the
   synced skills. Where they differ, the product wins, and the difference is reported as a Product
   delta so this skill's references can be updated.
5. The outputs are stamped "Built against <fingerprint>". A BYOA agent refreshes the skills again
   before building and warns you if the product moved on.

With no Launchpad MCP server connected, the run uses already installed skills or the bundled
references, says so, and records a gap. You can also run the script by hand:

```bash
python3 scripts/sync_product_skills.py inspect --zip ~/Downloads/skills.zip
python3 scripts/sync_product_skills.py install --zip ~/Downloads/skills.zip --skills-root .agents/skills --dry-run
```

## After a run

1. In Blueprint, paste sections 1 and 2 of `blueprint.md` into *Application purpose* and
   *Functional description*, and upload the file as a supporting asset. If `.md` is not
   accepted, convert it, for example `pandoc blueprint.md -o blueprint.docx`.
2. Compare what Blueprint generates with `blueprint.md` section 3 (scope counts and the
   "Do not create" list). Remove anything extra before downloading the Blueprint file.
3. Import into Launchpad Studio in a development branch. Work through the Build tracker in
   `app/00-index.md`, starting with `app/01-foundation-validation.md`, with the AI Assistant or a
   BYOA agent. Finish with `app/12-release-checklist.md` and merge once validated.

## Update

- **Launchpad knowledge** lives in `references/02-launchpad-concepts.md` (concepts, what the
  import creates, rule authoring facts, sources) and `references/10-build-prompts.md` (which rule
  types assistants can create, skills per rule type, build patterns). Runs override them with the
  synced product skills; when a run reports Product deltas, fold them into these files and update
  the "Last verified" date and `metadata.last-verified` in `SKILL.md`.
- **Mapping rules** are in `references/03`–`09`; **templates** are in `assets/templates/`.
  Keep the ID prefixes and headings stable: the templates and the mechanical checks in
  `references/07` depend on them.
- After any change, bump `metadata.version` in `SKILL.md` and rebuild the portable prompt by
  hand: create `portable/migrate-to-launchpad.prompt.md` with a short header (skill
  version; "paste this whole file"; "where the instructions say read references/… or
  assets/templates/…, use the matching section below"), then the `SKILL.md` body without its
  frontmatter, then each file in `references/` in name order, then each file in
  `assets/templates/` in name order. Put a separator line and `FILE: <path>` before each file.
  You can ask any AI assistant to do this assembly.
- Keep `SKILL.md` under 500 lines, and its wording tool-neutral ("read the file", "write the file").

## Layout

```text
SKILL.md                     workflow and non-negotiable rules
README.md                    this file
references/01–12             playbook, Launchpad concepts, mapping rules, quality checklist, code constructs, build prompts, product skills sync, post-import reconciliation
assets/templates/            inventory, blueprint, app index and app file templates
scripts/                     sync_product_skills.py (optional, Python 3 standard library only)
portable/                    single-file prompt for tools without skill support
```

The conversion needs no language or runtime. Python 3 is used only by the optional sync script.
