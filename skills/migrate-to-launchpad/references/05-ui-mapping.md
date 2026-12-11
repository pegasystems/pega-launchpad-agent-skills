# UI → Views, landing pages and portals

> **Read this file when:** phase 3 for every S-UI item, and phase 5 when writing app/09.

## 8.5 UI → Views, landing pages and portals (references/05)

| Source UI | Launchpad target |
|---|---|
| Create form or first wizard page | Create stage form (case creation fields) |
| Multi-page wizard | Process with several Collect Information steps, one form View per step |
| Step-specific form | Form View for that step (exists after import; describe only the changes) |
| Record detail page | Full Page View / Full Object Display, Details partial Views, Preview |
| Side panel or summary | Partial View (Details template), primary fields |
| Table with filters | List View on a Data Page; list-based landing page; table Insight |
| Dashboard, KPIs, charts | Insights on a dashboard landing page, or Insights in the case UI |
| Tabs | Tabbed landing page or Details (sub tabs) |
| Action buttons and modals | Step submit, optional user actions, Data Type User Actions |
| Conditional fields or sections | Conditional logic in Views (Boolean Decisions; When rules are deprecated) |
| Client-side validation | Validation rules and field settings |
| Role-based navigation | One Portal per Persona and channel, with its landing pages |
| My tasks or inbox | Todo widget, worklists, Get Next Work |
| Chat widget | Agent shown in the Case Type or Data Type, or on a landing page |
| File upload | Attachment field |
| Notification bell or toasts | Notifications, Pulse |
| Public customer form | Web self-service channel; web embed if it sits on another site |
| Brand and theme | Theme, Portal settings |
| Visual with no built-in equivalent | Custom UX component, as a last resort, flagged in app/99 |
| State management, routing, API clients, CSS frameworks | Excluded (the platform renders Views) |

**Screen correlation card (app/09), one per source screen.** These are card fields, outside the
Build prompt:

- ID; source screen (route, component files, Personas, purpose).
- Screenshot(s): file name(s), or "none — mapped from code only". Where a screenshot exists, take the field order, labels, columns, actions and status wording from it.
- Target: View type and template · owner (Case Type or Data Type) · location (stage › process › step, UX tab, Rules Library, or a landing page in a Portal).
- Created by the import? Yes, partly or no. If yes or partly, the Build prompt describes only the changes ("change the generated View X to …").
- Build route, Depends on, Fields used, Acceptance criteria, Source evidence (app-file template).

The **Build prompt** (references/10) holds the build detail, because the AI Assistant cannot see the
screenshot:

- Fields in display order, with exact names and labels. Mark new fields with their DM- ID in the card's Fields used line.
- Data sources (Data Pages and parameters).
- For each Reference and Embedded Data field: display mode, columns, row View, who may add, edit, delete and reorder, search fields and Data Page parameters (references/08-data-relationships.md §8.7.6).
- Actions: submit step, optional action, user action, start case or run automation.
- Visibility and editability conditions (Boolean Decision IDs and names).
- Validations (validation rule IDs and names).
- Read-only AI output shown as rich text (paragraph display, read only) when the connector returns HTML.

Landing pages, Insights, Portals and Theme get UI- items of their own, with Build prompts naming the
Persona, the Portal, the pages in navigation order, and each Insight's measure, dimension and filter.
Branding seen in screenshots (colours, logo) goes into a Theme item; logo files are uploaded in
Studio (Studio steps).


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
