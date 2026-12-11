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
