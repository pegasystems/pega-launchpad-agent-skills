# Repository analysis playbook

> **Read this file when:** phase 1 (reconnaissance), before reading any source file.
> Return to it in phase 2 for the inventory rules.

## 1. Reading order

Read the repository in this order. Move on from a category as soon as it is understood.
Write findings into `app/98-source-inventory.md` as you go, one module at a time.

1. README, docs, specs, ADRs and descriptions of sample data.
2. Dependency manifests, to identify the stack and where things live.
3. Data layer: ORM models, schemas, DTOs and types, the latest migration state, seeds and fixtures.
4. Business layer: services, domain logic, validators, enums, state machines, permission checks.
5. API layer, for analysis only: routes and controllers show user actions, sequences, guards and validations.
6. AI layer: LLM SDK calls or HTTP calls to model providers, prompt files and templates, tool or function definitions, agent loops, retrieval and embeddings, evaluation code, model names and settings. Look for any vendor's SDK and for environment variables that hold model API keys.
7. Integrations: outbound HTTP clients and SDKs, email and SMS, file storage, queues, webhooks.
8. Jobs: schedulers, cron, workers, event consumers.
9. UI: routes, pages, forms, tables, dashboards, modals, role-based navigation, client-side validation, chat widgets. **Then the screenshots** (supplied by the user or found in the repository): match each screenshot to a route, and note fields, labels, order, actions, tables, charts and status wording.
10. Tests: unit, integration and end-to-end tests. These are the source of acceptance criteria.
11. Configuration: environment-variable names only, and feature flags.

## 2. Never read

Dependency folders (`node_modules`, `.venv`, `venv`, `vendor`, `bower_components`), build
output (`dist`, `build`, `out`, `target`, `.next`, `bin`, `obj`), lock files, generated
clients, minified files, binaries, images and media, and caches. **Exception:** screenshots of the
application's own screens (for example `docs/screenshots/`, `screenshots/`, images referenced from
the README) are a primary input; view them. Read environment files
for **variable names only**. Never copy a value.

## 2a. Screenshots

- Search for screenshot folders (`screenshots`, `screens`, `docs/images`, `docs/assets`) and for
  image links in the README and docs. Add the user's screenshots, if any were supplied.
- Name evidence by file name, for example `screenshot 05-claim-step-2.png`. Never copy images into
  the outputs, and never transcribe real personal data visible in them.
- One screenshot can show several components (a page with a dialog open); one screen can need
  several screenshots (each wizard step, each role's view). Record every pairing.
- From a screenshot, capture: role and portal, screen purpose, field labels in display order,
  required markers, help text, buttons and links, table columns and filters, charts and KPIs,
  status labels, empty states, error and confirmation messages, branding (colours, logo).
- A screen visible only in a screenshot (no matching route found) is still an S-UI item, with Basis
  Inferred. A route with no screenshot is an S-UI item with "none" in its Screenshot(s) column.
- **Static prototypes and mock-ups** (a stand-alone HTML page, a design file export): treat each
  screen they show like a screenshot. If it matches a real screen, add it to that S-UI row as extra
  evidence. If it shows a screen the app does not implement, record an S-UI row with Basis Inferred
  and raise a Q- item ("build this screen or drop it?"). If it carries only branding, record it as
  Theme input on the portal UI- card.

## 3. Where to look, by stack

| Stack | Data layer | Business logic | Actions (analysis only) | Jobs | UI |
|---|---|---|---|---|---|
| FastAPI | `models/`, SQLAlchemy `Mapped[...]` classes, Pydantic `schemas/`, Alembic `versions/` | `services/`, `core/`, enum modules | `APIRouter` decorators (`@router.get/post`), `Depends(...)` guards | background tasks, `asyncio` workers, Celery, APScheduler | separate front end (see below) |
| Django | `models.py`, `migrations/` | `services.py`, `forms.py` (validation), signals, `permissions.py` | `urls.py`, `views.py`, DRF `viewsets`, `serializers.py` | Celery tasks, management commands | `templates/`, admin registrations |
| Flask | SQLAlchemy models, Marshmallow schemas | blueprints' service modules | `@app.route`, `@bp.route` | Celery, RQ, cron scripts | `templates/` (Jinja) |
| Express / NestJS | Prisma `schema.prisma`, TypeORM `@Entity`, Mongoose schemas, `*.dto.ts` | `*.service.ts`, guards, pipes, class-validator decorators | `router.get/post`, `@Controller` / `@Get` / `@Post` | `@Cron`, Bull/BullMQ processors, node-cron | separate front end |
| Spring | `@Entity` classes, `*Repository`, Flyway/Liquibase migrations | `@Service` classes, Bean Validation annotations, `@PreAuthorize` | `@RestController`, `@RequestMapping` | `@Scheduled`, `@KafkaListener`, `@RabbitListener` | Thymeleaf templates or a separate front end |
| .NET | EF Core `DbContext`, entity classes, `Migrations/` | services, FluentValidation, `[Authorize(Roles=…)]` | Controllers, minimal API `MapGet/MapPost` | `IHostedService`, Hangfire, Quartz | Razor pages, Blazor components |
| Rails | `app/models/`, `db/schema.rb` | models' validations and callbacks, `app/services/`, Pundit/CanCan policies | `config/routes.rb`, `app/controllers/` | ActiveJob, Sidekiq, whenever | `app/views/` |
| React | TypeScript types and interfaces, Zod schemas | hooks, form validation | API client modules (analysis only) | — | `src/pages/`, `src/routes/`, router config, `components/` |
| Next.js | TypeScript types, Zod schemas | server actions, route handlers | `app/api/**/route.ts`, `pages/api/` (analysis only) | — | `app/**/page.tsx`, `pages/`, `layout.tsx`, middleware or proxy (route guards) |
| Angular | interfaces, models | services, guards, reactive form validators | HTTP services (analysis only) | — | routing modules, `*.component.ts/html` |
| Vue | TypeScript types, Pinia/Vuex stores | composables, form validation | API modules (analysis only) | — | `router/index`, `views/`, `pages/` (Nuxt), `components/` |
| Go | structs with `db`/`json` tags, GORM models, `sqlc` queries, migrations | `service/`, `internal/`, `domain/` packages, validators | `http.HandleFunc`, Gin/Echo/Chi/Fiber routes | goroutine workers, cron libraries | separate front end, `html/template` |
| PHP / Laravel / Symfony | Eloquent models, Doctrine entities, `database/migrations` | services, Form Requests, policies, observers | `routes/web.php`, `routes/api.php`, controllers | queued jobs, `app/Console/Kernel` schedule | Blade or Twig templates, Livewire |
| Kotlin / Ktor / Micronaut | data classes, Exposed tables, JPA entities | services, validators | `routing { }`, controllers | coroutines, schedulers | separate front end |
| Serverless (AWS Lambda, Azure Functions, Cloud Functions) | DynamoDB/Cosmos table definitions, IaC resource files | each handler's body | handler triggers (HTTP) | timer and queue triggers | separate front end |
| Python apps without a web framework (Streamlit, Gradio, CLI, notebooks, scripts) | dataclasses, Pydantic models, dataframes, CSV schemas | functions and notebook cells in run order | — (widgets and CLI arguments are user actions) | `schedule`, cron entries, loops | Streamlit/Gradio widgets (each page or tab is a screen) |
| LLM agent frameworks (LangChain, LangGraph, LlamaIndex, CrewAI, AutoGen, Semantic Kernel, OpenAI Agents SDK, DSPy) | state schemas, memory classes, Pydantic output models | graph nodes, chains, agents, tools, prompt templates, routers and conditional edges | — | — | chat UI, if any |
| Mobile (Flutter, React Native, Swift, Kotlin Android) | model classes, local database schemas | view models, blocs, services | API clients (analysis only) | background tasks | screens, navigation graph |

Monorepos and mixed stacks: identify each deployable unit first, then apply its row. Stacks not
listed: apply the same categories (data, business logic, actions, jobs, UI) by searching for the
hints in section 4.

## 4. Search hints

Search the repository for these terms to find each category quickly. Then read only the matching files.

| Category | Search for |
|---|---|
| Entities and relationships | `class .*Model`, `@Entity`, `CREATE TABLE`, `ForeignKey`, `relationship(`, `references`, `@ManyToOne`, `has_many`, `belongs_to`, `cascade` |
| Lifecycles | `status`, `state`, `Enum`, `transition`, `PENDING`, `APPROVED`, `REJECTED` |
| Rules and thresholds | `validate`, `threshold`, `limit`, `max_`, `min_`, `score`, `priority`, `if .* >` |
| AI | `openai`, `anthropic`, `claude`, `gemini`, `genai`, `bedrock`, `vertex`, `nvidia`, `mistral`, `cohere`, `ollama`, `huggingface`, `transformers`, `langchain`, `langgraph`, `llamaindex`, `crewai`, `autogen`, `semantic_kernel`, `dspy`, `prompt`, `completion`, `chat`, `messages=`, `tools=`, `response_format`, `embedding`, `vector`, `_API_KEY` |
| Integrations | `httpx`, `requests`, `fetch(`, `axios`, `RestTemplate`, `HttpClient`, `smtp`, `twilio`, `s3`, `storage`, `webhook` |
| Jobs | `cron`, `schedule`, `queue`, `worker`, `celery`, `@Scheduled`, `setInterval` |
| Roles and ownership | `role`, `permission`, `authorize`, `guard`, `is_staff`, `isAdmin`, `owner`, `created_by`, `user_id ==` |
| Notifications | `send_mail`, `sendEmail`, `notify`, `sms`, `pdf`, `template` |
| Logic units (S-FN) | service and domain functions called from handlers, jobs and pipelines; `def `, `function `, `func `, `fun `, `public .*\(`; module-level constants (`UPPER_CASE =`); settings objects; `global`, class attributes holding state |
| Webhooks received | `webhook`, `callback`, `@csrf_exempt`, signature checks on incoming requests |

## 5. Inventory rules (phase 2)

- One row per finding. ID format: `S-<PREFIX>-<NN>` with two or more digits, numbered from 01 within each prefix (for example `S-AI-03`).
- Evidence: `path:start-end` and the symbol name, for example `backend/app/models/claim.py:31-90 (Claim)`.
- Mark each row **Evidenced** (seen in code) or **Inferred** (deduced; say from what).
- Relationships go into the relationship register (one row per relationship) as well as the S-REL table.
- Read each AI prompt and each scoring or routing function in full; they become GEN- cards and Decisions. For everything else, read only enough to name it and cite it.
- **Logic units (S-FN):** record one S-FN row per function, method, handler body or pipeline node that holds business logic, orchestration, an AI call or an integration call. Note who calls it (handler, job, pipeline, UI), its arguments, the locals that carry meaning, what it returns, and what it writes or calls. Skip getters, plumbing and framework glue. Read these functions in full.
- **Variable register:** for each S-FN row, add one register row per argument, meaningful local, attribute read or written, module-level variable or constant, configuration value and return value. Record kind, type, lifetime (call, request, record, session, process, configuration) and who reads or writes it. Phase 3 decides the Launchpad element with references/09 §9.2.
- Tests and fixtures: record the scenarios worth keeping (S-TST), with the expected result.
- Authentication, API exposure and infrastructure: record them as S-EXC with evidence. Do not analyse them further.
- After each module, update the **Run state** block so an interrupted run can resume.

## 6. When the repository cannot be read (chat-only)

Ask the user to paste, in this order: the file tree; the README; data models or schemas;
routes or controllers; LLM and prompt files; UI routes or pages; **screenshots of each screen**
(attached images). Build the inventory from what is pasted. Mark anything not pasted as a GAP-
item in `app/99`.
