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
