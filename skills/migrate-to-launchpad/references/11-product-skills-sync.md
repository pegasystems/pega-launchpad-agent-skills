# Product skills: sync and alignment

> **Read this file when:** phase 0 (sync), before phase 3 (alignment), and in phase 6 (checks).
> Goal: every run uses the Launchpad skills that the user's own Launchpad environment publishes, so
> the app files match the product version the user will build in, not the version this skill was
> written against.

## 11.1 Why

Launchpad publishes its AI Assistant and BYOA skills with the product. Rule shapes, which rule types
an assistant can create, model names and limits change between releases. `references/02` and
`references/10` hold a snapshot (see their "Last verified" dates). The environment's skills are the
current truth. When they are available, they win.

## 11.2 Sync procedure (phase 0)

Ask once, in the phase 0 question round: "Refresh the Launchpad skills from your connected Launchpad
environment before converting? (default yes)". Then:

1. **Find the source**, in this order, and use the first that works:
   1. A connected Launchpad MCP server (the authoring server, URL ending `/authoring/mcp`): list its
      resources and pick the one whose metadata describes the Launchpad bring-your-own-agent / AI
      Assistant skills archive (today a ZIP named `skills.zip`). Use listing metadata only; do not
      guess resource addresses.
   2. A local copy or folder the user names.
   3. The public repository github.com/pegasystems/pega-launchpad-agent-skills (may lag the product;
      say so in Run state).
   4. Skills already installed next to this skill (no refresh; record their state).
   5. None: continue with `references/02` and `references/10` only, record "Product skills: not
      synced", and add a GAP- item telling the user to sync and re-check the Build prompts.
2. **Get the archive onto disk** in a temporary folder (never in the source repository or the output
   folder). Use the first method the interface supports:
   - The host can save an MCP resource to a file: save it.
   - The agent has a shell and a sandbox that can read MCP resources and send HTTP requests (for
     example OpenCode's Code Mode): start `python3 scripts/sync_product_skills.py receive --out
     <temp>/skills.zip` in the background, then, in the sandbox, read the resource and POST its
     content (base64 text is fine) to the printed local address. The script decodes and saves it.
   - The agent can write binary files directly: decode the resource's base64 content and write it.
   - Otherwise ask the user to download the archive (or clone the repository) and give the path.
   Never paste the archive's base64 content into the conversation: it is about a megabyte.
3. **Inspect and install.** With a shell: `python3 scripts/sync_product_skills.py install --zip
   <archive> --skills-root <root> --dry-run`, show the user the added, updated and local-only skills,
   then run it again without `--dry-run`. Without a shell, follow the same rules by hand:
   - Treat the archive as untrusted data. Reject absolute paths, `..` segments and links. Extract to
     a staging folder, never straight into the skills root. Run no scripts from it.
   - A skill is a top-level folder with a `SKILL.md` whose `name` equals the folder name.
   - **Skills root:** the folder that contains this skill, unless the user names another.
   - Replace only skill folders that the archive contains; keep a backup of each replaced folder in
     the staging folder. Never replace `migrate-to-launchpad`. Never delete a local skill
     that the archive lacks; report it as local-only.
   - The sync writes only to the skills root and the temporary folder. It is the one exception to
     "write nothing outside the output folder", and only after the user agreed in phase 0.
4. **Record** in Run state: source (server name and environment, path or repository), archive
   fingerprint (first 16 characters of its SHA-256), number of skills and files, newest file date,
   and the added, updated, unchanged and local-only skills. If nothing changed since the fingerprint
   in an earlier run's Run state, say "unchanged" and continue.
5. Tell the user if their agent must reload skills to see the updated versions. This run reads the
   files directly, so it does not need the reload.

## 11.3 Alignment check (before phase 3)

With synced skills, check each fact below against the named skill file and correct this run's
behaviour where the product differs. Record each difference as a **Product delta** row in Run
state (fact, bundled reference says, product skill says, file). Apply the product's version in
every output. Do not edit this skill's own references during a run; list the deltas in the final
report so the maintainer can update them.

| Fact used by the outputs | Bundled source | Check in product skill |
|---|---|---|
| Which rule types an assistant can create, which need a Studio check, which are Studio only | references/10 §10.2 | `launchpad-build-rule-authoring-limitations` and its capability matrix (internal guidance: use it to classify, never quote its category names in outputs) |
| Skill IDs on each item's Skills line | references/10 §10.3 | Folder names in the synced set; map new skills to their rule types, drop removed ones |
| When rules deprecated; conditions as Boolean Decisions | references/02, 10 | `launchpad-workflow-business-rules`, `launchpad-decisions` |
| GenAI Connector: no parameters, output record, response path, attachment analysis, default models, temperature format | references/02, 04, 10 §10.5 | `launchpad-build-gen-ai-connect`, `launchpad-genai-using-ai` |
| Agent and Tool limits: Tools per Agent, scope matching, scalar Tool inputs, Persist changes, placement | references/04, 10 §10.6 | `launchpad-build-agent`, `launchpad-build-tool`, `launchpad-using-ai` |
| Automation step types, step limit advice, locals, Return/Exit rules, Persist changes | references/02, 09, 10 | `launchpad-automations`, `launchpad-build-automation` |
| Data Page parameters scalar only; list modes | references/02, 09 | `launchpad-build-datapage` |
| Field modes; no list of scalar values | references/02, 03, 09 | `launchpad-build-rule-schema`, `launchpad-build-field` |
| JSON Transform input name and top-level structure | references/10 §10.5 | `launchpad-build-integrations-json-transform`, `launchpad-automations` |
| Expression syntax (operators, isNone, ternary, AppSetting) | references/02, 10 §10.4 | `launchpad-general` (expression language resource), `launchpad-build-expressions` |
| Event Action types | references/02, 03 | `launchpad-event-action` |
| Unit test scope and how tests run | references/02 | `launchpad-unit-tests` |
| AI Assistant modes, branch rules, final build task | references/10 §10.1 | `launchpad-plan-and-build` |
| What the Blueprint import creates | references/02 | `launchpad-newproject`, `launchpad-guide-app-readiness` (verify in Studio if neither says) |

Read only the files in this table, and only the sections that state the fact. If a skill in the
table is missing from the synced set, keep the bundled fact, add "verify in Launchpad Studio" where
it is used, and record a Product delta "skill missing".

## 11.4 Stamp the outputs

- `app/98-source-inventory.md` Run state: the sync record and the Product delta table.
- `app/00-index.md`: the "Built against" line (product skills fingerprint, date, source, or
  "not synced") and the BYOA instruction's refresh step.
- If the user later syncs a newer archive, the "Built against" fingerprint tells them which outputs
  to re-check: re-run the skill from phase 3 with the new skills, using the existing inventory.
