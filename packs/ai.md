# AI agents and Claude Code

Agents, prompts, context and skills: 63 skills in 4 packs. `./setup.sh --pack=ai` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Agent design and multi-agent work

`./setup.sh --pack=ai/agents` adds 32 skills: agents, MCP servers, RAG, memory and research loops.

| Skill | What it does |
|---|---|
| [`agent-designer`](../skills/agent-designer/SKILL.md) | Use when the user asks to design a multi-agent system, pick an orchestration pattern (supervisor/swarm/pipeline), generate tool schemas for agents, or evaluate... |
| [`agent-protocol`](../skills/agent-protocol/SKILL.md) | Inter-agent communication protocol for C-suite agent teams. |
| [`agenthub`](../skills/agenthub/SKILL.md) | Multi-agent collaboration plugin that spawns N parallel subagents competing on the same task via git worktree isolation. |
| [`ar-loop`](../skills/ar-loop/SKILL.md) | Start an autonomous experiment loop with user-selected interval (10min, 1h, daily, weekly, monthly). |
| [`ar-resume`](../skills/ar-resume/SKILL.md) | Resume a paused experiment. |
| [`ar-run`](../skills/ar-run/SKILL.md) | Run a single experiment iteration. |
| [`ar-setup`](../skills/ar-setup/SKILL.md) | Set up a new autoresearch experiment interactively. |
| [`ar-status`](../skills/ar-status/SKILL.md) | Show experiment dashboard with results, active loops, and progress. |
| [`autoresearch-agent`](../skills/autoresearch-agent/SKILL.md) | Autonomous experiment loop that optimizes any file by a measurable metric. |
| [`bdi-mental-states`](../skills/bdi-mental-states/SKILL.md) | This skill should be used when modeling agent mental states with BDI concepts: beliefs, desires, intentions, RDF-to-belief transformations, rational agency... |
| [`collab-proof`](../skills/collab-proof/SKILL.md) | Use when you want to understand what Claude contributed vs what you drove in a session. |
| [`dispatching-parallel-agents`](../skills/dispatching-parallel-agents/SKILL.md) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`engineering-advanced-skills`](../skills/engineering-advanced-skills/SKILL.md) | Index of 37 advanced engineering agent skills for Claude Code, Codex, Gemini CLI, Cursor, OpenClaw. |
| [`engineering-skills`](../skills/engineering-skills/SKILL.md) | Index of the engineering-team skills bundle for Claude Code, Codex, Gemini CLI, Cursor, OpenClaw, and 6 more tools. |
| [`goal-prompt`](../skills/goal-prompt/SKILL.md) | Drafts copy-paste-ready /goal commands for goal mode in Claude Code and Codex. |
| [`harness-engineering`](../skills/harness-engineering/SKILL.md) | This skill should be used when designing autonomous agent harnesses: research loops, evaluation scaffolds, locked and editable surfaces, durable logs, novelty... |
| [`hosted-agents`](../skills/hosted-agents/SKILL.md) | This skill should be used when designing hosted or background agent infrastructure: sandboxed execution, remote coding environments, warm pools, session... |
| [`hub-board`](../skills/hub-board/SKILL.md) | Read, write, and browse the AgentHub message board for agent coordination. |
| [`hub-eval`](../skills/hub-eval/SKILL.md) | Evaluate and rank agent results by metric or LLM judge for an AgentHub session. |
| [`hub-init`](../skills/hub-init/SKILL.md) | Create a new AgentHub collaboration session with task, agent count, and evaluation criteria. |
| [`hub-merge`](../skills/hub-merge/SKILL.md) | Merge the winning agent's branch into base, archive losers, and clean up worktrees. |
| [`hub-run`](../skills/hub-run/SKILL.md) | One-shot lifecycle command that chains init → baseline → spawn → eval → merge in a single invocation. |
| [`hub-spawn`](../skills/hub-spawn/SKILL.md) | Launch N parallel subagents in isolated git worktrees to compete on the session task. |
| [`hub-status`](../skills/hub-status/SKILL.md) | Show DAG state, agent progress, and branch status for an AgentHub session. |
| [`llm-cost-optimizer`](../skills/llm-cost-optimizer/SKILL.md) | Use proactively whenever LLM API costs come up -- or should. |
| [`loop-library`](../skills/loop-library/SKILL.md) | Discover, find, compare, audit, repair, adapt, and design repeatable AI-agent loops with explicit triggers, actions, verification, stopping conditions... |
| [`mcp-builder`](../skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. |
| [`memory-systems`](../skills/memory-systems/SKILL.md) | This skill should be used for persistent semantic memory in agent systems: cross-session knowledge retention, entity tracking, temporal validity, graph or... |
| [`multi-agent-patterns`](../skills/multi-agent-patterns/SKILL.md) | This skill should be used when designing multi-agent systems that need context isolation, supervisor or swarm coordination, explicit handoffs, parallel... |
| [`rag-architect`](../skills/rag-architect/SKILL.md) | Use when the user asks to design a RAG pipeline, choose a chunking strategy or embedding model, pick a vector database, or evaluate retrieval quality... |
| [`tool-design`](../skills/tool-design/SKILL.md) | This skill should be used for the tool-interface layer of an agent system specifically: writing tool descriptions agents can route on, designing tool schemas... |
| [`workflow-builder`](../skills/workflow-builder/SKILL.md) | Design and write deterministic multi-agent workflow scripts (.js files in .claude/workflows/) for Claude Code's Workflow tool. |

## Prompts and evaluation

`./setup.sh --pack=ai/prompts` adds 7 skills: prompt design, governance and evals.

| Skill | What it does |
|---|---|
| [`advanced-evaluation`](../skills/advanced-evaluation/SKILL.md) | This skill should be used for advanced LLM evaluation: LLM-as-judge systems, direct scoring, pairwise comparison, rubric calibration, evaluator bias... |
| [`cross-eval`](../skills/cross-eval/SKILL.md) | /cross-eval <memo> — Multi-model consensus on a board memo or strategy brief. |
| [`evaluation`](../skills/evaluation/SKILL.md) | This skill should be used when building agent evaluation systems: deterministic checks, regression suites, multi-dimensional rubrics, quality gates, production... |
| [`prompt-engineer-toolkit`](../skills/prompt-engineer-toolkit/SKILL.md) | Turns marketing prompts into tested, versioned production assets: A/B prompt evaluation against structured test cases, immutable prompt version history with... |
| [`prompt-governance`](../skills/prompt-governance/SKILL.md) | Use when managing prompts in production at scale: versioning prompts, running A/B tests on prompts, building prompt registries, preventing prompt regressions... |
| [`self-eval`](../skills/self-eval/SKILL.md) | Honestly evaluate AI work quality using a two-axis scoring system. |
| [`senior-prompt-engineer`](../skills/senior-prompt-engineer/SKILL.md) | Use when the user asks to optimize prompts, design prompt templates, evaluate LLM outputs with an eval set, measure RAG retrieval quality, validate agent/tool... |

## Context and token use

`./setup.sh --pack=ai/context` adds 14 skills: context engineering, compression and handovers.

| Skill | What it does |
|---|---|
| [`agent-handover`](../skills/agent-handover/SKILL.md) | A handover system for work that runs across many sessions, accounts or agents, so that any session can be cut off and the next one picks up without loss. |
| [`caveman`](../skills/caveman/SKILL.md) | Ultra-compressed communication mode. |
| [`context-audit`](../skills/context-audit/SKILL.md) | Audits what Claude Code loads into every session (CLAUDE.md files, the auto-memory index, connectors and their tools) and trims it without losing anything. |
| [`context-compression`](../skills/context-compression/SKILL.md) | This skill should be used when long-running agent sessions need context compression, structured summarization, compaction, token-per-task optimization, or... |
| [`context-degradation`](../skills/context-degradation/SKILL.md) | This skill should be used for diagnosing and mitigating context degradation: lost-in-middle failures, context poisoning, context clash, context confusion... |
| [`context-engine`](../skills/context-engine/SKILL.md) | Loads and manages company context for all C-suite advisor skills. |
| [`context-engineering`](../skills/context-engineering/SKILL.md) | Optimizes agent context setup. |
| [`context-fundamentals`](../skills/context-fundamentals/SKILL.md) | This skill should be used to explain or reason about the foundational concepts of context engineering: what context is, the anatomy of a context window, how... |
| [`context-optimization`](../skills/context-optimization/SKILL.md) | This skill should be used for improving context efficiency: context budgeting, observation masking, prefix or KV-cache strategy, partitioning, token-cost... |
| [`filesystem-context`](../skills/filesystem-context/SKILL.md) | This skill should be used when agent work needs file-backed context: durable scratchpads, tool-output offloading, just-in-time discovery, cross-agent handoff... |
| [`latent-briefing`](../skills/latent-briefing/SKILL.md) | This skill should be used when the user asks to "share memory between agents", "KV cache compaction for multi-agent", "orchestrator worker context", "latent... |
| [`routine`](../skills/routine/SKILL.md) | Drops reasoning effort to medium for the rest of this turn. |
| [`skills-handoff`](../skills/skills-handoff/SKILL.md) | Compact the current conversation into a handoff document for another agent to pick up. |
| [`slicing-code-context`](../skills/slicing-code-context/SKILL.md) | Selects bounded, graph-informed source slices with Trailmark and delegates focused code analysis or patch-proposal work to a smaller subagent. |

## Skills and Claude Code setup

`./setup.sh --pack=ai/claude-code` adds 10 skills: writing and testing skills, coaching and troubleshooting.

| Skill | What it does |
|---|---|
| [`behuman`](../skills/behuman/SKILL.md) | Use when the user wants more human-like AI responses — less robotic, less listy, more authentic. |
| [`chrome-mcp-troubleshooting`](../skills/chrome-mcp-troubleshooting/SKILL.md) | Diagnose and fix Claude in Chrome MCP extension connectivity issues. |
| [`claude-coach`](../skills/claude-coach/SKILL.md) | Personal coach that teaches users to become Claude power users. |
| [`git-guardrails-claude-code`](../skills/git-guardrails-claude-code/SKILL.md) | Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. |
| [`sample-skill`](../skills/sample-skill/SKILL.md) | Sample Text Processor |
| [`skill-tester`](../skills/skill-tester/SKILL.md) | Validate, test, and score the quality of skills within the claude-skills ecosystem. |
| [`wizard`](../skills/wizard/SKILL.md) | Generate an interactive bash wizard that walks a human through steps only they can perform. |
| [`write-a-skill`](../skills/write-a-skill/SKILL.md) | Create new agent skills with proper structure, progressive disclosure, and bundled resources. |
| [`writing-for-agents`](../skills/writing-for-agents/SKILL.md) | Writing documents for agents. |
| [`writing-skills`](../skills/writing-skills/SKILL.md) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
