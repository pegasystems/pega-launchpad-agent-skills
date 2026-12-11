<!--
TEMPLATE for blueprint.md. Copy everything below this comment, replace every <…>, and delete this comment.

WRITING RULES

- Use business language. No code identifiers, file paths, endpoints, tables, JSON, frameworks or vendor names.
- Use singular Title Case nouns for Case Types, Data Objects and fields, and one verb phrase per step.
- State the scope explicitly, so that Blueprint does not invent or merge items.
- Stay focused on what Blueprint models: workflows, data, Personas, channels, integrations and AI steps. Detail belongs in the app files. Aim for roughly 1,500–4,000 words.
- Use Blueprint's own field types: Text, Boolean, Currency, DateTime, Date, Decimal, Email, Integer, Percentage, Phone, Time and URL, plus Attachment, User Reference, Embedded fields and Case or Data references. Write long text and locations as Text with a note; app/02 changes their type after import.
- Describe relationships in words ("refers to", "holds", "a copy taken at"), never as keys or tables. Embedded groups go one level deep (references/08-data-relationships.md §8.7.4).
- Leave platform fields out of the data model: created and updated date and user, case ID, status, name, description, urgency and resolution data already exist on every record (references/03 §8.2.1). Never list a field called Name, Description or Status; give a business-specific field a distinct name (for example "Incident Description").
-->

# <Application Name>: Blueprint input

> Input for Pega Launchpad Blueprint. Copy sections 1 and 2 into "Application purpose" and "Functional description", then upload this file as a supporting asset.

## 1. Application purpose
<1–2 sentences: the problem solved and the outcome. No features, no technology.>

## 2. Functional description
<120–250 words: main capabilities, processes, users, decisions and information. End with one sentence that fixes the scope by name, for example: "The application has exactly <N> case type(s), <names>; <M> data object(s), <names or "no data objects">; and <K> personas, <names>." Blueprint reads this field first and does not reliably honour section 3 alone (references/12 §12.1).>

## 3. Business context and scope
- Industry: <…> · Sub-industry: <…> · Department/function: <…>
- Country/region: <…> · Language: <…>
- Scope: exactly <N> Case Types, <M> Data Objects and <K> Personas, as listed below. Do not add or merge others.
- Do not create: <adjacent processes, objects, personas, stages and integrations that Blueprint is likely to add for this industry but that the source does not have>.
- Out of scope: user sign-in and identity (provided by Launchpad), exposing APIs (provided by Launchpad), technical infrastructure.

## 4. Personas

| Persona | Type (employee, customer, partner) | Description | Channels | Works on |
|---|---|---|---|---|
| <Persona> | <…> | <…> | <e.g., web portal (power user), mobile, web self-service, conversational self-service, email> | <Case Types / Data Objects and actions> |

### 4.1 Access by persona

| Persona | Case Type / Data Object | Create | View | Update | Approve | Notes (e.g., "own records only") |
|---|---|---|---|---|---|---|

### 4.2 Work queues

| Work queue | Members (Persona) | Receives |
|---|---|---|

## 5. Case Types

### 5.1 <Case Type name>
- Description: <…>
- Started by: <Persona/channel, or automatically when …>
- Case creation fields: <all fields captured in the Create stage, across all its steps>
- Statuses: <status set by each stage>; resolution statuses: <one per end state, for example Resolved-Approved, Resolved-Rejected>
- Parent/child cases: <…>
- Attachment categories: <…>
- Release: <MLP 1 / later> (optional)

#### Lifecycle

| # | Stage (type) | Process | Step | Step type | Performed by | Purpose |
|---|---|---|---|---|---|---|
| 1 | Create (create) | <…> | <…> | Collect information | <Persona> | <…> |
| 2 | <Stage> (primary) | <…> | <…> | AI step | System | <what the AI produces> |
| 3 | <Stage> (primary) | <…> | <…> | Approval | <Persona / work queue> | <…> |
| A1 | <Rejected> (alternate) | <…> | <…> | Send notification | System | <…> |

Step types: Collect information · Approval · Automation · AI step · Agent step · Decision · Send notification · Create child case · Wait. Use the closest type Blueprint offers.

- Decisions (business terms): <If … then …>
- Service levels: <step or stage: goal, deadline, escalation>
- Notifications: <who is told what, and when>
- Key business rules: <plain-language list; detail lives in the app files>

#### Data model

| Field | Type | Records | Required | Primary | Description / allowed values |
|---|---|---|---|---|---|
| <Field> | <Text, Boolean, Currency, DateTime, Date, Decimal, Email, Integer, Percentage, Phone, Time, URL, Picklist, Calculated, Attachment, User Reference, Reference → <Data Object or Case Type>, Embedded → <group>> | <Single or Multiple (Reference, Embedded, Attachment)> | <Y/N> | <Y/N> | <…> |

#### Embedded groups

**<Group name>** (<Single or Multiple>; part of this case: <why no other record needs it>)

| Field | Type | Required | Description |
|---|---|---|---|

#### Relationships
- Each <Case Type> refers to <one / several> <Data Object> (<chosen from existing records by …>).
- Each <Case Type> holds <one / several> <group> (<entered by …>; part of the case).
- <Snapshot name>: a copy of the <Data Object> details taken at <step>; it does not change afterwards.
- Related cases: <Case Type> (<why they are linked>).

## 6. Data Objects

### 6.1 <Data Object name>
- Description: <…>
- System of record: <Launchpad | external system name>
- Used by: <Case Types>

| Field | Type | Records | Required | Primary | Description |
|---|---|---|---|---|---|

Embedded groups and relationships: same format as in 5.1.

## 7. Integrations (external systems of record)

| System | Purpose | Data Objects | Read / Create / Update | Notes |
|---|---|---|---|---|

## 8. AI in the workflow

| Where (Case Type › Stage › Step) | What the AI does | Inputs | Outputs | Human check |
|---|---|---|---|---|

Assistants:

| Assistant | Helps (Personas) | Appears in | Can do |
|---|---|---|---|

## 9. Reports and insights
- <Name>: <measure> by <dimension>, for <Persona>

## 10. Glossary

| Term | Meaning |
|---|---|
