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
