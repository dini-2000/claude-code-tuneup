# Writing and documents

Plain writing, decks and documents, notes: 24 skills in 3 packs. `./setup.sh --pack=writing` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Plain writing and editing

`./setup.sh --pack=writing/prose` adds 11 skills: drafting, editing and internal communication.

| Skill | What it does |
|---|---|
| [`brief`](../skills/brief/SKILL.md) | /brief <topic> — Generate a one-page strategy brief from an office-hours intake. |
| [`content-humanizer`](../skills/content-humanizer/SKILL.md) | Makes AI-generated content sound genuinely human — not just cleaned up, but alive. |
| [`doc-coauthoring`](../skills/doc-coauthoring/SKILL.md) | Guide users through a structured workflow for co-authoring documentation. |
| [`internal-comms`](../skills/internal-comms/SKILL.md) | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. |
| [`internal-narrative`](../skills/internal-narrative/SKILL.md) | Build and maintain one coherent company story across all audiences — employees, investors, customers, candidates, and partners. |
| [`markdown-html-orchestrator`](../skills/markdown-html-orchestrator/SKILL.md) | Use when a user wants to convert any markdown file in their Claude project into a single-file, lightly-interactive HTML — long-form documents (specs, plans... |
| [`md-document`](../skills/md-document/SKILL.md) | Converts long-form markdown (specs, RFCs, reports, plans, explainers) into a single-file, lightly-interactive HTML document with sticky TOC, scrollspy, search... |
| [`md-review`](../skills/md-review/SKILL.md) | Converts a markdown PR writeup or code review (one with ```diff fenced blocks and severity-tagged > [!BLOCKER]/[!MAJOR]/[!MINOR]/[!NIT] callouts) into a... |
| [`named-persona-adversarial-review`](../skills/named-persona-adversarial-review/SKILL.md) | Code review through the lens of real engineers' documented philosophies (Torvalds, Thompson, Carmack, Kent Beck, Jobs, Cagan). |
| [`stop-slop`](../skills/stop-slop/SKILL.md) | Remove AI writing patterns from prose. |
| [`team-communications`](../skills/team-communications/SKILL.md) | Write internal company communications — 3P updates (Progress/Plans/Problems), company-wide newsletters, FAQ roundups, incident reports, leadership updates... |

## Decks, documents and graphics

`./setup.sh --pack=writing/decks` adds 3 skills: slides, PDFs and visual documents.

| Skill | What it does |
|---|---|
| [`decks-docs-graphics`](../skills/decks-docs-graphics/SKILL.md) | Design and build slide decks, paged PDF documents and graphics with this kit (talks, lessons, pitches, reports, papers, proposals, letters, CVs, invoices... |
| [`md-slides`](../skills/md-slides/SKILL.md) | Converts a markdown deck (slides separated by three-dash horizontal rules or by `# ` H1 headings, with optional `<!-- notes: ... |
| [`slides`](../skills/slides/SKILL.md) | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |

## Notes, inbox and knowledge bases

`./setup.sh --pack=writing/notes` adds 10 skills: Obsidian, web clipping, inbox and personal wikis. It also puts `obsidian-markdown` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`capture`](../skills/capture/SKILL.md) | Captures and organizes chaotic brain dumps into a structured, actionable system with zero information loss. |
| [`defuddle`](../skills/defuddle/SKILL.md) | Extract clean markdown content from web pages using Defuddle CLI, removing clutter and navigation to save tokens. |
| [`inbox-setup`](../skills/inbox-setup/SKILL.md) | One-time setup skill that builds a personalized inbox triage knowledge base via interactive interview. |
| [`inbox-triage`](../skills/inbox-triage/SKILL.md) | Runs a full inbox triage using the knowledge base created by the 'inbox-setup' skill. |
| [`json-canvas`](../skills/json-canvas/SKILL.md) | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. |
| [`knowledge-ops`](../skills/knowledge-ops/SKILL.md) | Use when a Head of Ops, Knowledge Manager, or TPM-Internal needs to author, validate, or clean up company SOPs and internal runbooks (procurement intake... |
| [`llm-wiki`](../skills/llm-wiki/SKILL.md) | Use when building or maintaining a persistent personal knowledge base (second brain) in Obsidian where an LLM incrementally ingests sources, updates... |
| [`obsidian-bases`](../skills/obsidian-bases/SKILL.md) | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. |
| [`obsidian-cli`](../skills/obsidian-cli/SKILL.md) | Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more. |
| [`obsidian-markdown`](../skills/obsidian-markdown/SKILL.md) | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax. |
