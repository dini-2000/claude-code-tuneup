# Research and learning

Desk research, academic work, interviews and teaching: 15 skills in 4 packs. `./setup.sh --pack=research` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Desk research and reports

`./setup.sh --pack=research/desk` adds 6 skills: sourced research, dossiers and market research.

| Skill | What it does |
|---|---|
| [`deep-research`](../skills/deep-research/SKILL.md) | Run a disciplined, multi-source research investigation for a high-stakes question or decision — fan-out web search across many channels, parallel sub-agents... |
| [`dossier`](../skills/dossier/SKILL.md) | Decision-grade entity research skill — produces a hypothesis-tested dossier on a specific company, person, nonprofit, or government org, not a generic profile. |
| [`market-research`](../skills/market-research/SKILL.md) | Use when doing upstream market-research methodology — sizing a market as TAM/SAM/SOM computed BOTH top-down and bottoms-up (never a single unsourced number)... |
| [`research`](../skills/research/SKILL.md) | Default entry point for any research request — a hybrid router that classifies the question deterministically and either delegates to a specialist research... |
| [`research-ops-skills`](../skills/research-ops-skills/SKILL.md) | Use when planning, funding, scoping, or synthesizing enterprise research across workstreams — clinical study design, R&D program finance, market... |
| [`research-summarizer`](../skills/research-summarizer/SKILL.md) | Structured research summarization agent skill for non-dev users. |

## Academic research

`./setup.sh --pack=research/academic` adds 4 skills: literature reviews, grants, patents and proofs.

| Skill | What it does |
|---|---|
| [`grants`](../skills/grants/SKILL.md) | NIH grant research skill for clinical researchers. |
| [`litreview`](../skills/litreview/SKILL.md) | Academic literature orientation skill that searches papers via free keyless APIs (PubMed E-utilities + OpenAlex) by default — with the Consensus MCP as an... |
| [`patent`](../skills/patent/SKILL.md) | Patent prior-art and landscape intelligence skill — not generic patent help. |
| [`writing-lean-proofs`](../skills/writing-lean-proofs/SKILL.md) | Writes and reviews structured Lean 4 proofs and designs Lean libraries following Mathlib conventions. |

## Interviews and meetings

`./setup.sh --pack=research/interviews` adds 3 skills: user interviews, meeting notes and UX research.

| Skill | What it does |
|---|---|
| [`interview-me`](../skills/interview-me/SKILL.md) | Extracts what the user actually wants instead of what they think they should want. |
| [`meeting-analyzer`](../skills/meeting-analyzer/SKILL.md) | Analyzes meeting transcripts and recordings to surface behavioral patterns, communication anti-patterns, and actionable coaching feedback. |
| [`ux-researcher-designer`](../skills/ux-researcher-designer/SKILL.md) | UX research and design toolkit for Senior UX Designer/Researcher including data-driven persona generation, journey mapping, usability testing frameworks, and... |

## Teaching and learning

`./setup.sh --pack=research/teaching` adds 2 skills: courses, syllabi and being taught a topic.

| Skill | What it does |
|---|---|
| [`syllabus`](../skills/syllabus/SKILL.md) | Generates a curated supplementary reading list from any course syllabus using Consensus academic search. |
| [`teach`](../skills/teach/SKILL.md) | Teach the user a new skill or concept, within this workspace. |
