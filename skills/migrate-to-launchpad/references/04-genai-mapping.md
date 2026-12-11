# LLM usage → GenAI Connector, Agent and Tools

> **Read this file when:** phase 3 for every S-AI item, and phase 5 when writing app/06 and app/07
> (together with references/10-build-prompts.md §10.5 and §10.6).

## 8.4 LLM usage → GenAI Connector, Agent and Tools (references/04)

Any LLM call becomes a Launchpad GenAI Connector or Agent, whatever the vendor (Anthropic Claude,
OpenAI, Google Gemini, NVIDIA, Mistral, Bedrock, Azure OpenAI, local models) and whatever the
wrapper (vendor SDK, raw HTTP, LangChain, LlamaIndex, LangGraph, CrewAI, AutoGen, Semantic
Kernel, DSPy). Never a REST connector to the vendor, never custom code.

**Choosing between them:**

| Use a GenAI Connector when | Use an Agent (with Tools) when |
|---|---|
| The task is bounded, with defined inputs and outputs: extract, classify, summarize, score with a rationale, draft, translate, detect anomalies or PII, analyse an attachment | A user converses with it (chat), asks open-ended questions about case or application data, or needs multi-turn help |
| It runs at a fixed point in the lifecycle: an automated or AI step, or a call from an Automation | It must choose among several actions at run time (tool calling) |
| Its result is written to fields | It should start cases or route users to workflows (application-level assistant) |

**Deterministic first.** If the source uses an LLM for something rules can decide exactly (matching
codes, thresholds, lookups, formatting), convert it to a Decision, Function or Data Page and record
the change as a GAP- item. Keep the LLM only for genuine ambiguity, reading documents and images,
and generating text.

**Pattern mapping:**

| Source pattern | Launchpad design |
|---|---|
| Single prompt returning JSON or structured output (Pydantic or Zod schema, function-calling schema, `response_format`) | GenAI Connector whose system prompt demands JSON with exact keys, a JSON Transform that deserializes it, and a calling Automation that maps the keys to fields. Include a sample JSON. |
| Single prompt returning free text | GenAI Connector; the calling Automation sets one Text field from the response. If the text has structure (sections, lists), ask for plain HTML and show it read-only as rich text |
| Document or image extraction (one call per file, OCR then LLM, or vision call) | One GenAI Connector analysing the attachment field: it reads every file in it in one call. Add a human verification step where confidence matters. |
| Prompt variables, f-strings, template placeholders | Field references in the prompt. A connector takes no parameters: any value that is not already a scalar Field becomes a "… for Prompt" Field set by the calling Automation (references/09 §9.2 rule 3) |
| Lists or nested objects passed into a prompt | A Text helper Field filled by the calling Automation (For Each, one line per row) |
| Tool-calling loop or chat assistant | Agent. Each source tool becomes a Tool: a read-only lookup becomes a knowledge Tool on a Data Page; a state-changing action becomes an action Tool on an Automation; "create X" becomes an action Tool whose Automation creates a case of that Case Type. At most five Tools per Agent, all with the Agent's scope, scalar inputs only |
| Coordinator with sub-agents, multi-step pipeline, graph of LLM nodes | Use the Case lifecycle as the orchestrator: the coordinator becomes stages and steps; each sub-agent or node becomes a GenAI Connector with its calling Automation (or an Agent where conversation is required); shared state becomes case fields; conditional edges become Decisions; handoffs become assignments. |
| Human handoff or escalation tool | Assignment routed to a Persona or Work Queue (or an escalation child case) |
| Guards and hooks (verification before action, caps, approval thresholds) | Boolean Decisions, Decisions, Validations and Approval steps in the lifecycle, repeated in the Agent's guardrails |
| Session memory, conversation state or scratch state | Case fields (the case holds the state); Agent conversation history is managed by the platform |
| System prompts and prompt templates | Rewritten in vendor-neutral language with variables replaced by exact Launchpad field names |
| Output-format instructions inside prompts | Keep a "reply with only a JSON object" instruction, with exact keys, types and allowed values matching the JSON Transform. Drop vendor-specific schema parameters |
| Output parsing and cleaning in code (`json.loads`, schema validation, clamping, default values) | JSON Transform, then steps in the calling Automation (or a Decision Table) that apply the same cleaning; a "produced nothing" path for empty or invalid responses |
| Model IDs, temperature, max tokens | A model preference (fast and low cost → `pega-default-fast`; strong reasoning, long documents, images or user-facing text → `pega-default-smart`) and a temperature as text from "0.0" to "1.0". Pick from Launchpad's list of available models; never name the source vendor in blueprint.md |
| Embeddings, vector search, RAG | Open decision (Q- item). Options: Agent knowledge Tools over Data Pages, a REST connector to an existing retrieval service, or attached reference documents. |
| Streaming, prompt caching, token accounting, retries, client-side model routing, fallbacks between vendors | Handled by the platform; record as an EXC item |
| Evaluations, LLM-as-judge, golden data sets | Unit Test rules on the GenAI Connector and scenario tests in app/11 |
| PII masking or content filters in code | Launchpad GenAI data security plus Agent guardrails; list the sensitive fields |

**One card per LLM task.** A task is one job with one output, not one call site. When the source
used several call sites for the same job only because of the input format (for example text
extraction for typed documents and image transcription for scans), merge them into one GEN- card,
because a GenAI Connector reads all files in an attachment field, in any format the model supports.
List every merged call site and S-AI item in its source evidence. Never merge different jobs.

**GenAI Connector card (app/06).** Item fields per the app-file template. Its Build prompt (or two
prompts, references/10 §10.5) contains: purpose · owner (Case Type or Data Type) · where it runs
(Case Type › stage › step, or the Automation that calls it) · prompt input Fields to create (with
the DM- IDs) · attachment field, if any · system prompt (rewritten, ending with the JSON-only
instruction and exact keys) · user prompt with `[field: …]` references · model preference and
temperature · JSON Transform: direction, top level, sample JSON (equal to the sample output) ·
output-mapping table (JSON key → field, type, allowed values) · calling Automation: locals, steps,
failure path (empty or low-confidence result → status field and route to a human step) · wiring
step · data sensitivity · Done when, with real examples from tests or fixtures.

**Agent card (app/07).** Item fields per the app-file template. Its Build prompt contains: scope and
placement (Case Type, Data Type, Persona, or landing page) · Personas who use it · instructions
(no dynamic data) · guardrails · response style and tone · knowledge (Tools on Data Pages, and
Additional context only when every conversation needs it, with the reason) · Tools (TL- IDs, at most
five, same scope) · starter and quick-select questions · model preference · escalation path ·
where the Agent widget is added · access each Persona needs · two or three scripted acceptance
conversations (in Acceptance criteria).

**Tool card (app/07).** Item fields per the app-file template. Its Build prompt contains: name and a
description that tells the Agent when to use it (no double quotes) · type (knowledge or action) ·
backing rule (Data Page or Automation, created first) · scalar inputs with names and types matching
the backing rule · output matching the backing rule · whether it asks the user for confirmation ·
"Persist changes" on the action Automation's Set steps · constraints.
