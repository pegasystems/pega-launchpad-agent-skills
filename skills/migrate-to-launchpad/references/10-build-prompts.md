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
