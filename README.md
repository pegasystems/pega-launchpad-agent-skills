# Pega Launchpad Agent Skills and UX Builder

[Pega Launchpad](https://launchpad.io) helps teams build AI-powered workflow applications that automate work, connect people when needed, and run on an enterprise-ready platform. You can explore Launchpad and start building with a free trial.

## Get started with Launchpad

1. [Start for free on Launchpad](https://launchpad.io/sign-up) and follow the sign-up steps.
2. Use Launchpad to explore an idea and build an application.
3. Add an AI coding assistant helper from this repository when you want help with Launchpad development.

## Agent helpers in this repository

This repository offers two complementary helpers. They are separate and can be installed independently or together. See [INSTALL.md](INSTALL.md) for all installation options and setup steps.

| Helper | What it provides |
| --- | --- |
| **Launchpad agent skills** | A collection of task-specific instructions for AI coding assistants, covering Launchpad MCP, DX APIs, web embedding, custom functions, Custom UX components, custom React front ends, app videos, app home pages, dynamic launchpad learning courses, and migrating existing applications to Launchpad. Choose the skills relevant to your work. |
| **Launchpad UX Builder plugin** | A guided, end-to-end workflow for building Custom UX components: it discovers your app, recommends a component, generates a theme-aware preview, and helps build and publish it. It requires an MCP-capable assistant and Launchpad access with permission to publish Custom UX. |

### Launchpad agent skills

The standalone skills are reusable across supported AI coding tools. Browse the collection:

- [Initial setup for connecting Launchpad to MCP-capable tools](skills/launchpad-byoa-mcp-initial-setup/SKILL.md)
- [Calling Launchpad via DX APIs](skills/launchpad-dx-apis/SKILL.md)
- [Embedding Launchpad with Web Embed](skills/launchpad-webembed/SKILL.md)
- [Creating Custom UX components](skills/launchpad-ux-custom-components/SKILL.md)
- [Creating custom functions](skills/launchpad-custom-function/SKILL.md)
- [Building custom React front ends](skills/launchpad-ux-custom-frontend/SKILL.md)
- [Turning a Launchpad app into a video](docs/app-to-video.md)
- [Turning a Launchpad app into a home page](docs/app-to-homepage.md)
- [Generate a local web page to interactively learn about launchpad and your launchpad app](skills/launchpad-learning-course/SKILL.md)
- [Migrating an existing application to Launchpad](skills/migrate-to-launchpad/README.md)

#### Migrate an existing application to Launchpad

The `migrate-to-launchpad` skill reads an existing application repository (any language or framework) plus screenshots of its screens, and produces the inputs to rebuild it on Launchpad:

- **`blueprint.md`**: a Blueprint-ready description in business language (purpose, scope, Personas, Case Types with stages and steps, Data Objects, integrations, AI steps, glossary). Paste sections 1 and 2 into Blueprint and upload the file as a supporting asset.
- **`app/` folder**: numbered build files for everything the Blueprint import does not create (data model refinements, access, integrations, business rules, GenAI Connectors, Agents, case lifecycle wiring, Views and portals, jobs, tests, release checklist). Each item has a ready-to-paste prompt for the Launchpad AI Assistant or an MCP-connected coding agent, or Studio steps, plus a build tracker, source inventory and traceability.

The skill always asks for screenshots and also looks for them in the repository (for example `docs/screenshots`), then uses them to map each source screen to a Launchpad View, landing page or portal. Authentication and API exposure are excluded because Launchpad provides them. See the [skill guide](skills/migrate-to-launchpad/README.md) for how it works and the full output structure.

### Launchpad UX Builder plugin

The plugin is for a more specific job: guiding an assistant through the full Custom UX component workflow, from app discovery to preview and publishing. See the [UX Builder plugin guide](plugins/launchpad-ux-builder/README.md) for its capabilities and requirements.

## More information

- [Installation and setup](INSTALL.md)
- [Launchpad Support Portal](https://launchpad.io/LaunchpadSupport)
