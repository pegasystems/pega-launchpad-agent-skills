# Relationships: References, Embedded Data and child Cases

> **Read this file when:** phase 3, before deciding any S-ENT or S-REL item; phase 4 for the data model and Relationships lists; phase 5 for relationship cards (app/02) and display settings (app/09).

## 8.7 Relationships: References, Embedded Data and child Cases

How records relate decides the Views, Data Pages, reports and AI inputs that follow, so settle it in blueprint.md: Blueprint creates these fields and the import carries them into the application. The requester's principle applies throughout: keep data in one place and refer to it.

## 8.7.1 How each construct works

| Construct | What the field holds | Where the data lives | Records | Typical display in a View | Use for |
|---|---|---|---|---|---|
| Reference → Data Type | The key of the referenced record or records; other values are read through the Data Type's Data Page | Once, in the Data Type (Launchpad records or an external system of record) | Single or list | Dropdown, autocomplete or table to choose; a link to the record when read-only | Shared master data: customers, policies, products, providers |
| Reference → Case Type | The IDs of other cases | In the other case, which keeps its own lifecycle | Single or list | Link to the case; table of linked cases | Peer cases: related claims, "duplicate of", a follow-up raised separately |
| Embedded Data (single record) | The values themselves, inside the owning case or record | Only in the owner; it does not change when other records change | Single | Field group | Value objects (address, bank details) and point-in-time snapshots |
| Embedded Data (list of records) | Rows inside the owning case or record | Only in the owner | List | Table editable in rows or through a dialog, field group list, read-only table | Child rows owned by one parent: line items, injuries, AI-extracted findings |
| Child Case (case hierarchy) | A separate case created by the parent's process | In the child, with its own stages, assignments and SLAs | Many children per parent | The child's own Views; child cases listed on the parent | Work that needs its own lifecycle, owner or SLA |
| User Reference | A user of the application | Platform user records | Single | Search box or dropdown | A person chosen by role (adjuster, reviewer). Blueprint offers it; verify what the import creates in Launchpad |
| Picklist | One value from a fixed list | The field definition | Single | Dropdown or radio buttons | Labels with no attributes that business users do not maintain |

**Behaviour the skill relies on** (verify the items marked "verify"):

- Launchpad's field type is called Reference. It points to a Data Type or a Case Type and captures one record or a list of records. Views show it as a dropdown (or autocomplete) or as a table.
- When a field references an object, Launchpad adds a Reference field to the referenced object's data model (the reverse field). Model each relationship once, on the side that holds the key, and use the reverse field for "related items" lists. After import, check the reverse field's name in app/01 and rename it in app/02 if needed.
- Embedded Data is stored inside the owning Case or Data record. It suits data that users enter on that record and that no other record needs. A Data Type's structure can be reused as Embedded Data, so the same Data Type can be referenced in one field and embedded as a snapshot in another.
- Every Reference reads its records through a Data Page. For an external system of record, that Data Page is backed by an integration (app/04). Filtered or dependent choices use Data Page parameters.
- An embedded table can show columns from a nested single-record Embedded Data field. A list inside a list cannot be a table column; it needs its own View (the add/edit dialog or a field group). This is Pega Platform behaviour; verify in Launchpad.
- Pega Platform documents that reference fields do not support create, update and delete operations directly. In Launchpad, creating or editing a referenced record from inside a case needs a Data Type User Action or an Automation (verify).
- Pega Platform's Query field (a read-only list from a Data Page with parameters) is not listed in the Launchpad documentation. Use the reverse Reference field, or a list View or Insight over a Data Page.
- Data Types can have their own Lifecycle (processes, child Cases, Automations). Master data that needs only a simple maintenance flow can stay a Data Type with a Lifecycle instead of becoming a Case Type.
- In Blueprint, a new field is a scalar type, Attachment, User Reference, an Embedded field (with its own sub-fields) or a Case or Data reference. Embedded fields and references take "Number of Records": Single or Multiple. The import carries this structure into the application; deeply nested Embedded Data is manual work after import.

## 8.7.2 Decision procedure

Apply these rules to every S-ENT and S-REL item. Take the first rule that fits and record its number in the inventory.

1. **Own lifecycle** (status, assignee, approvals, SLA): Case Type. If another case's process creates it and waits for or rolls up its result, make it a child Case. Otherwise link the two with a Reference → Case Type.
2. **Shared or maintained on its own** (several parents point to the same record; users pick it rather than type it; it has its own admin screens, CRUD endpoints or imports; it must always show current values): Data Type, linked by a Reference (single or list).
3. **Owned** (exactly one parent; created and edited only inside the parent; deleted with the parent; never searched or reported on its own): Embedded Data (single or list).
4. **Point-in-time copy needed** (price at order time, address at submission, policy terms on the loss date, an AI result as produced): keep the Reference for choosing the record, and add an Embedded Data snapshot that an Automation fills at a named step (an AUT- item). Do not add snapshots "just in case".
5. **Derived read-only list** (open claims for this customer, a case's documents): do not store it. Use the reverse Reference field, or a list View or Insight over a Data Page with a parameter.
6. **Enumeration:** a label only becomes a Picklist. If it has attributes (limits, SLA days, an active flag) or business users maintain it, use a Data Type and a Reference. If it varies by subscriber, use Configuration Settings.
7. **Still unclear:** raise a Q- item that states both options and the trade-off.

**Links to users** (a reviewer, an assignee, an owner, `created_by`): none of rules 1–7 applies. Decide with the "Key to the users table" row in §8.7.3 (User Reference for a person chosen by role; routing for assignees; `created_by` and `updated_by` not modelled), and record **U** in the Rule column.

**Tie-breakers:**

- If rules 2 and 3 both seem to fit, choose the Reference, so the data stays in one place.
- If the source reports across child rows independently of their parents (for example, totals by category across all claims), prefer a Data Type that references the parent, or raise a Q- item. Check Insight support for Embedded Data in your version.
- Child Cases are for work, not for data. Do not turn a child table into a child Case unless rule 1 applies.

## 8.7.3 Source signals

| Source signal | Decision | Notes |
|---|---|---|
| Many-to-one foreign key to a table with its own CRUD (for example, a claim's policy) | Reference (single) on the entity that holds the key | The reverse list appears on the target |
| One-to-many collection with cascade delete and no endpoints of its own (for example, claim lines) | Embedded Data (list) | An ordering column becomes "allow reordering" in the View |
| One-to-one table or value object always loaded with the parent (address, bank details) | Embedded Data (single) | |
| One-to-many where the rows have a status, an assignee or their own endpoints | Child Case Type | Data sharing goes to app/08 |
| Join table with only the two keys | Reference (list) on the side where users choose | Check "Creating many-to-many relationships between objects" in the Launchpad documentation |
| Join table with its own fields (role, share, dates) | Embedded Data list on the owning side, each row holding a Reference plus the extra fields; or an association Data Type if the link is shared or reported | |
| Key to the users table (`assigned_to`, `reviewer_id`) | User Reference for people chosen by role; routing rules for assignees | `created_by` and `updated_by` are not modelled (the platform records audit data) |
| Self-reference (`parent_id`) | Reference to the same Data Type | A tree display is a Q- item |
| Polymorphic link (a target type plus a target id) | Comments become Pulse; files become Attachment fields; otherwise one Reference per target type, or a Q- item (check "Dynamic referencing in Case Types and Data Types") | |
| JSON column with a known shape | Embedded Data (single or list), generated from a JSON sample | |
| JSON column with no fixed shape (metadata, raw payloads) | Not modelled; Text if users must read it; a Q- item if logic depends on it | |
| Lookup or enum table | Rule 6 | |
| Data fetched from an external API and not stored | Data Type with an external system of record, plus a Reference | Data Page and integration in app/04 |
| LLM structured output that is a list (extracted items, risk factors) | Embedded Data (list) as the GenAI Connector's output target | Map it in the GEN card |
| Denormalised copy (a customer name stored on the claim) | Drop it and show the referenced field, unless it is a deliberate snapshot (rule 4) | |
| Totals or counts kept in sync by code | Calculated fields over the Embedded Data or Reference list | app/02 |

## 8.7.4 In blueprint.md

- Fill the Type and Records columns of each data model table: Reference → <Data Object or Case Type>, Embedded → <group>, User Reference or Attachment, with Single or Multiple.
- Define each embedded group's fields in a table directly under the data model. Go one level deep only.
- Add a short Relationships list in plain words: "Each Claim refers to one Policy, chosen from existing policies." "Each Claim holds several Claim Lines, entered on the claim." Name each snapshot and say when it is taken.
- List child cases on the Case Type's "Parent/child cases" line, with when they are created.
- Never write "foreign key", "join table", "ID column" or table names.

## 8.7.5 In the app files

| File | What to specify |
|---|---|
| app/01 | Each relationship arrived with the right type, target and records; note the reverse fields the import created |
| app/02 | One relationship card per S-REL item that needs work after import (see below) |
| app/04 | The Data Page and integration behind each Reference to an external system of record |
| app/05 | Validations on rows and lists (at least one line, no duplicate entries, totals within a limit); Automations that copy snapshots or create referenced records |
| app/06, app/07 | GenAI Connector outputs that fill Embedded Data lists. For Agents, check "Fields supported by Case Agents"; where a Reference or Embedded Data field is not supported, add a knowledge Tool over a Data Page |
| app/08 | Child Case creation, fields prefilled in the child, values passed back to the parent, and whether the parent waits for its children |
| app/09 | Display settings for every Reference and Embedded Data field (references/08-data-relationships.md §8.7.6) |

**Relationship card (app/02):** DM- ID · the relationship in words · kind (Reference, Embedded Data or child Case) and records · owning side · reverse field name · Data Page and parameters for filtered or dependent choices · snapshot fields, with the step and the AUT- item that copies them · nested Embedded Data deeper than one level · many-to-many set-up · retirement behaviour (usually an "active" flag and a filtered Data Page instead of deleting shared records; raise a Q- item if the source cascades deletes into shared data) · uniqueness (business key fields) · calculated fields over lists · load order for CSV seed data (referenced Data Types first) · source evidence. The card's settings go into its Build prompt (references/10); CSV seed data loading is Studio steps.

## 8.7.6 Correlating relationships with Views (references/05)

| Source UI pattern | Field | Display in the View |
|---|---|---|
| Dropdown or typeahead filled from another entity | Reference (single) | Dropdown for short lists; autocomplete for long lists, with the search fields named |
| Dependent dropdowns (a customer, then that customer's policies) | Reference whose Data Page parameter comes from the first field | Parameter mapping in the UI- card |
| Multi-select of existing records (chips, checkbox list) | Reference (list) | Table with row selection (verify the multi-select options) |
| Grid with "add row", or repeating form rows | Embedded Data (list) | Table editable in rows for a few columns; table with an add/edit dialog (and its row View) for many fields; field group list for a few card-style rows. State who may add, edit, delete and reorder |
| Nested sub-form (an address block) | Embedded Data (single) | Field group |
| Read-only "related items" tab on a detail page | Reverse Reference field, or a list View over a Data Page | Table in the Full Object Display or a Details tab |
| Link to another record | Reference (single, read-only) | Link to the record's preview or full page |
| Sub-tasks with their own status shown on the parent | Child Cases | Child case list on the parent |
| "Create new" button beside a picker | Reference plus a Data Type User Action, or the Create stage of a Case Type | Verify in Launchpad Studio |

## 8.7.7 Relationship register in app/98-source-inventory.md

| S-REL | From | To | Source form | Records | Delete behaviour | Evidence | Rule (8.7.2) | Decision | Reason |
|---|---|---|---|---|---|---|---|---|---|

Source form is one of: foreign key, join table, owned collection, JSON, self-reference or polymorphic link.

## 8.7.8 Worked example (illustrative names, not taken from the repository)

| Relationship | Decision | Why |
|---|---|---|
| Claim → Policy | Reference (single) → Policy Data Type | Shared master data that must stay current |
| Claim → Policy Snapshot | Embedded Data (single), copied at submission | The decision uses the terms in force on the loss date |
| Claim → Claim Lines | Embedded Data (list) | Owned by the claim; entered by the claimant or extracted by a GenAI Connector |
| Claim → Fraud Review | Child Case | Its own assignee, SLA and outcome |
| Claim → Related Claims | Reference (list) → Claim | Peer cases with their own lifecycles |
| Claim → Adjuster | User Reference, plus routing | A person chosen by role |
| Customer → Claims | Reverse Reference field, not modelled by hand | A derived list |

## 8.7.9 Pitfalls

- Embedding shared master data. The copies go stale.
- Modelling both directions by hand. Launchpad already adds the reverse field.
- Referencing data that the business needs frozen at a point in time.
- Keeping technical key fields as visible fields. The Reference holds the key.
- Nesting Embedded Data deeper than one level in blueprint.md.
- Making every child table a child Case.
- Storing lists that can be derived.
