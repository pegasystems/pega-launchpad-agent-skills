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
