# Code constructs → Launchpad elements

> **Read this file when:** phase 2, before recording S-FN items and the Variable register; phase 3,
> for every S-FN item and every Variable register row; phase 5, when writing the Source mapping
> and Build prompt of any item that comes from an S-FN item.

The other mapping files decide **what** a feature becomes (a Case Type, a GenAI Connector, a View).
This file decides **how the code inside it** becomes Launchpad rules: which values become Fields,
which become rule parameters, which become local variables, and which control-flow and library
constructs have a Launchpad equivalent. It applies to any language: the terms below (function,
argument, local, attribute, module) have an equivalent in every stack.

## 9.1 Launchpad's execution model, in code terms

| Code concept | Launchpad concept |
|---|---|
| A persisted object with a lifecycle (status, assignee, approvals) | A Case (Case Type rule, Category Case). Stages are phases, steps are states, action outcomes are transitions; Case Status is the system-managed status enum |
| A persisted object without a lifecycle | A Data record (Data Type) |
| An object's attributes | Fields on the Case Type or Data Type |
| A method on that object (`self`, `this`) | A rule scoped to that class (AppliesTo = the Case Type or Data Type). Inside it, `Primary` is the object |
| A static or free function that does not need an object | A context-free (library) rule: an Automation, Decision or Data Page with no AppliesTo object |
| A function body with steps | An Automation (ordered steps: Set, Call, For Each, When, Append, Remove, Create, Return, Exit) |
| A pure function that returns a value | A Decision (Expression, Table or Builder). If its only input is the object's own fields, also consider a Calculated field backed by that Decision |
| A predicate (returns true or false) | A Boolean Decision (Builder). When rules are deprecated; never create them |
| A read query (select … where …) | Query + Data Connection + Data Page (scalar parameters only), or the reverse Reference field |
| A request handler's input model | The View of the step or action (the View declares the writable fields) plus a Validation on the Action |
| A request handler's side effects after save | Post-processing Automation on the Action or step |
| Default values before a form opens | Pre-processing Automation on the Action or step |
| A call to an LLM | A GenAI Connector, invoked from an Automation (references/04) |
| A call to another system | Integration System + REST Connector + JSON Transform + Data Connection (references/03 §8.3) |
| A background job or queue consumer | An Automation step later in the lifecycle, a Scheduler running a context-free Automation, or a child Case for parallel work |

## 9.2 Variable scope decision (the Variable register)

Apply these rules, in order, to every value that a business-logic function reads or writes
(arguments, locals, attributes, module-level variables, constants, configuration, return values).
Take the first rule that fits and record it in the Variable register of
`app/98-source-inventory.md`.

1. **The object itself** (`self`, `this`, the entity passed as the first argument, the record
   loaded by id at the top of the function): **Primary**. Scope the rule to that class. Do not
   add it as a parameter.
2. **State that must outlive one rule run**: it is stored on the entity; read by another step,
   another rule, a View, a report or routing; shown to a user; kept across a multi-page form,
   a session or an AI pipeline (orchestrator state, scratch dicts, "context" objects); or used
   in a GenAI prompt. → **Field** on the Case Type or Data Type that owns the state. Name it in
   business terms; reuse an existing blueprint.md field if one holds the same fact.
3. **A value the caller supplies and that differs per call** (an argument that is not the object
   itself): → **Input parameter** of the rule. Keep it scalar when the rule is a Data Page or is
   called by a Tool (an object argument becomes its scalar ID, resolved inside the rule through a
   Data Page). GenAI Connectors take **no** parameters: such an argument becomes a Field (rule 2)
   that the calling Automation sets before the call.
4. **The current user** (`request.user`, `current_user`, `principal`): not a parameter. Read it in
   the rule through the platform's current-user Data Page (launchpad-design-patterns, "Read
   current user data").
5. **The function's result**: → **Output** of the rule. Automation: typed Output and a final
   Return step. Decision: its result type. Data Page: single record or list. If the function only
   changes the object, the Automation has no Output (blank output mode) and sets Primary's Fields.
6. **An intermediate value used only inside one function** (counters, accumulators, temporary
   lists, a parsed response, a created child record): → **Local variable** of the Automation,
   with its type (scalar, single record of a class, or list of a class). If it is used once,
   write the expression inline instead. Prefer a List or Math Function over a loop that only
   accumulates (Count, Sum, Average, Max, Min, Filter, Sort, All).
7. **A value that is the same for every record but that the business or a subscriber may change**
   (thresholds, limits, rates, base URLs, feature flags, model choice, prompt switches):
   → **Configuration Setting**, read with `@AppSetting:Name()`. Never copy the value, only the name.
8. **A fixed business constant used by one rule** (a weighting, a fixed label): → a literal in
   that one Decision or Automation, recorded in its item. If two rules need it, use rule 7.
9. **A secret** (API keys, passwords, tokens): → an **Authentication Profile** (by name), or
   excluded if it only served an LLM vendor or the excluded authentication.
10. **Technical plumbing** (database sessions, HTTP clients, loggers, retry counters, caches,
    locks, request and response objects, framework context): → **Not modelled**. Record it once
    as an EXC- item per category, not per variable.

**Type rules that change the decision:**

- A list of plain values (`list[str]`, `string[]`, tags) cannot be a Field or a local: Launchpad
  has no list of scalars. Use an Embedded Data list with one Text field, or a single Text field
  (one value per line) when the values are only displayed or sent to a prompt.
- A dict or map with known keys becomes Embedded Data with those fields; with unknown keys, Text
  (holding JSON) only if a user must read it, otherwise not modelled (or a Q- item).
- Money stored as minor units becomes Currency in major units; durations become Integer with the
  unit in the field name, or Date/DateTime arithmetic with Date and DateTime Functions.
- Nullable values: test with `isNone` (a field set to 0 or "" is not None).

## 9.3 Control flow and statements

| Source construct | Launchpad construct | Notes |
|---|---|---|
| Assignment `x = expr` | Set step (one Set step may hold several assignments) | To capture another rule's result, use Set with the call on the right-hand side, never a Call step |
| Call for side effects only | Call step (Automation, Decision, Function, Data Page, Data Connection, JSON Transform) | |
| `if` | When step with child steps | There is no else: add a second When with the negated condition |
| `if/elif/else` chain, `switch`, `match`, mapping dict | Decision Table (first matching row wins; default row) and one Set step | Put thresholds in the table, not in the Automation |
| Ternary | `a when condition otherwise b` | |
| `for x in collection` | For Each step | `continue` → Exit "Current iteration"; `break` → Exit "For each step" |
| `while` / loop until condition | No while step. Rewrite as For Each over a bounded list, a Function, or a process loop through steps | Raise a Q- item if the loop is unbounded |
| Recursion | No equivalent. Flatten into a For Each, or a Function as a last resort | Q- item |
| Early `return value` | Return step (typed Output) | |
| Early `return` in a void function | Exit step ("Automation") | A blank-output Automation cannot use Return |
| Append to a list / remove from a list | Append step (child steps set the new row's fields) / Remove step | |
| Create a record or child object | Create step; bind its Target to a local if later steps need it | Child cases: see references/08 and launchpad-design-patterns (parent/child) |
| List comprehension / filter / map | `List@Function:Filter(list, define { X as T -> condition })`, then For Each for mapping | |
| `sum`, `len`, `max`, `sort`, `any`, `all` | `Math@Function:Sum/Max/Min/Average`, `List@Function:Count/Sort/All` | |
| String formatting, f-strings, templates | `+` concatenation in an expression | There is no Concat function |
| Regular expression checks | `Text@Function:MatchesRegex` | |
| Date and time arithmetic | Date and DateTime Functions (`AddDate`, `DaysBetween`, `Now`, `TodayWithTimeZone`) | Functions default to GMT |
| Boolean operators `&&`, `||`, `!` | `and`, `or`, `<>` / negated condition; equality is `==` | Never `== true` on a Boolean Decision |
| Try/except, error codes | No try/catch and no rollback. Check inputs first (`isNone`, Boolean Decisions), write a status or failure Field, and route to a human step | State the failure path in the item |
| Transactions across several records | No transaction. Order the steps so the case record is written last, or add compensating steps | Note it in the item |
| Retries, back-off, time-outs, rate limits | Platform concerns for GenAI and integrations | EXC- item; a business retry becomes an optional action ("Rerun …") |
| Raise a validation error / return HTTP 400 or 422 with a message | Validation rule on the Action, with the same message | |
| Raise a permission error / return 403 | Access Role or Access Condition and Access Policy | references/06 keeps authorization |
| Assertions and guards before a state change | Validation, or a Boolean Decision that gates the step or optional action | Non-negotiable rule 6 |
| Logging, metrics, tracing | Not modelled (case history, field history and the platform tracer cover it) | EXC- item |
| Async/await, threads, task queues, workers | An Automation step (the case continues when it finishes), a Scheduler, or child Cases for parallel work | Concurrency settings are EXC- items |
| Event handlers, signals, model hooks (before save, after save) | Pre- or post-processing Automation on the Action, or a Calculated field | |
| Decorators that check roles | Access Roles | Authentication decorators are EXC- items |
| Interfaces, strategy classes, polymorphic subclasses | One Automation or Decision per variant, chosen by a Decision Table; or Class specialisation (verify in Launchpad Studio) | Q- item when subtypes have different fields |
| Utility functions used by many features | Context-free Decisions, Automations or Functions | Prefer the platform's Functions; custom code Functions are a last resort |
| Unit tests of a function | Unit Test rule (Automations, Decisions, Data Pages, GenAI Connectors only) | Studio only; manual run |

## 9.4 Library calls

| Source library use | Launchpad | Item file |
|---|---|---|
| ORM queries and repositories | Query, Data Connection, Data Page (list or single record); reverse Reference fields for "related items" | 02 |
| ORM `save`, `update`, `delete` on the current object | Nothing: the step's View and the case save persist it. In an Automation run outside the case save (an Agent Tool, a Scheduler), use "Persist changes" on the Set step | 05 |
| HTTP or SDK client to an external system | Integration System, REST Connector, JSON Transform, Data Connection, Authentication Profile; an Automation or Data Page calls it | 04 |
| HTTP or SDK client to an LLM vendor (any vendor, any wrapper library) | GenAI Connector plus its calling Automation and JSON Transform | 06 |
| Embeddings, vector stores, retrieval | Q- item (references/04) | 99 |
| JSON parse or serialise | JSON Transform (Deserialize or Serialize; the input parameter is named "JSONString"; deserialize into a shared result Data Type, references/12 §12.3) | 04 / 06 |
| File storage (S3, blob, disk) | Attachment field; Attachment Functions for system-created files | 02 |
| PDF or document generation | Document Template plus the platform's PDF Automation | 10 |
| Email or SMS send | Correspondence + Email Account + Send Email or Send Notification Automation | 10 |
| Cron, schedulers | Scheduler running a context-free Automation under an Access Group | 10 |
| Webhook receiver | Event Trigger + Event Action (Create Object only), then the created case's workflow does the work | 10 |
| ID or number generators, sequences | Case ID prefix, or an Automation (references/03) | 05 |
| Caching | Data Pages; otherwise not modelled | — |
| Feature flags and environment configuration | Configuration Sets and Settings | 03 |

## 9.5 Where the converted rule is wired

Every rule needs a caller and a consumer (launchpad-build-general, "No orphan rules"). Decide the
caller from **where the source calls the function**:

| The source calls the function from | Wire the Launchpad rule as |
|---|---|
| A create or submit request handler | Post-processing Automation of that step's Action, or an Automation step right after the step |
| A form's load or "new" handler | Pre-processing Automation of that step's Action |
| An orchestrator or pipeline after a state change | An Automation step in the process, in the source order |
| A background job started by a user action | An Automation step after the step that started it (the case waits for it) |
| A UI computed value or a model property | Calculated field (backed by a Decision) shown on a View |
| A UI visibility or enablement check | A Boolean Decision on the View field, region or action |
| Several places | A context-free or class-scoped rule called from each place; list every caller in the item |
| Nowhere reachable (dead code) | Not converted; record it as an EXC- or GAP- item with evidence |

## 9.6 Worked example (illustrative names)

Source (any language):

```text
PRIORITY_HIGH_SEVERITY = 75                      # module constant
def classify_priority(claim, severity_score):     # claim = the entity
    risk = claim.fraud_risk_level                  # attribute read
    if risk == "high": label = "investigation"
    elif severity_score > PRIORITY_HIGH_SEVERITY: label = "investigation"
    elif risk == "low" and severity_score < 50: label = "fast_track"
    else: label = "standard"
    claim.priority = label                         # attribute write
    return label
```

Variable register rows:

| Name | Kind | Launchpad element | Target | Reason (rule §9.2) |
|---|---|---|---|---|
| claim | argument (entity) | Primary | Motor Claim | 1 |
| severity_score | argument | Field | Severity Score | 2: shown to the adjuster and used by routing |
| PRIORITY_HIGH_SEVERITY | module constant | Literal in one rule | Determine Claim Priority | 8 (rule 7 if the business tunes it) |
| risk | local | Inline expression | `Primary.FraudRiskLevel` | 6: used once |
| label | local | Not needed | Decision result | 5 |
| claim.priority | attribute | Field | Claim Priority | 2 |
| return value | return | Output | Determine Claim Priority result (Text) | 5 |

Resulting rules: a Decision Table **Determine Claim Priority** (scoped to Motor Claim, inputs read
from Primary, rows in source order, default "Standard Review"), and a Set step
`Primary.ClaimPriority = Primary@Decision:DetermineClaimPriority()` in the Automation that the
source's orchestrator called, wired as an Automation step in the Assessment stage.
