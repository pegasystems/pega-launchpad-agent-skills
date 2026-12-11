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
