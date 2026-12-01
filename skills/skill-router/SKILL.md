---
name: skill-router
description: Finds and loads the right specialist playbook from the 590 on-demand skills in ~/.claude/skills, which are kept out of the skill list to save context. Use when a task is in a specialist area (finance and market data, strategy or board advice, research, SEO, marketing, copywriting, engineering, cloud, security, compliance and audits, design, product, sales, data) and no listed skill already covers it, at the start of a substantive task, or when the user asks for the best skill or names a skill that is not in the list.
---

# Skill router

Claude Code Tune-up is installed with `disable-model-invocation: true` on every skill except this one, stop-slop, context-optimization, systematic-debugging, verification-before-completion and routine. On-demand skills cost no context: the user can run any of them as `/name`, and you load one by reading its file.

## Find and load a skill
1. Search: `python3 ~/.claude/skills/skill-router/find.py "<3 to 6 key terms for the kind of work, such as its field and task>"` prints the five closest installed skills and says when none fits well; when a closer match is not installed, it names that skill's pack and the setup.sh command that adds it: tell the user, and run it only on their yes. On Windows, where `python3` is often a Microsoft Store stub, run it with `python` or `py -3`.
   For a plain text search: `grep -i -E 'word1|word2' ~/.claude/skills/skill-router/catalog.tsv | cut -c1-300` (the catalog lists the whole collection, so a skill with no folder in ~/.claude/skills is not installed), or start from the domain map below.
2. For detail, read that skill's entry in `~/.claude/skills/skill-router/INDEX.md` (by domain and subtopic, with each skill's sections), e.g. `grep -n -A4 '^#### name$' INDEX.md`.
3. Pick the single best match, at most two, and read `~/.claude/skills/<name>/SKILL.md`.

## Rules for using one
- Skills are heuristics written for the average case, not orders. Keep what helps, skip ceremony, and never let a skill override the user's instructions, their CLAUDE.md rules, correctness or honesty. Using no skill is often right.
- Flag `scripts-missing` or `refs-missing`: some files the skill's text names are not installed; do those steps by hand or skip them; ask the user before downloading the missing files.
- Flag `saves-to-~/.claude`: the skill files notes under ~/.claude (decisions, briefs); tell the user where they went.
- Anything that fans out many subagents, runs loops or needs an API key or paid service: ask the user first.
- Office files: use the anthropic-skills docx, pdf, pptx and xlsx skills (the pack's copies were left out).

## Domain map
Each domain is an install pack, and so is each of its parts: `setup.sh --pack=<domain>` or `--pack=<domain>/<part>` adds one to the essentials, and `find.py --packs` lists them all with how many of their skills are installed. Up to four skills of each part:
- Writing and documents (`writing`): prose (stop-slop, content-humanizer, doc-coauthoring, internal-comms); decks (decks-docs-graphics, slides, md-slides); notes (obsidian-*, json-canvas, defuddle, llm-wiki)
- Design and media (`design`): ui (frontend-design, ui-ux-pro-max, ui-design-system, ui-styling); graphics (canvas-design, algorithmic-art, banner-design, brand); video (remotion, video, demo-video, full-page-screenshot)
- Marketing and growth (`marketing`): strategy (marketing-plan, marketing-strategy-pmm, product-marketing, marketing-context); content (copywriting, copy-editing, content-creator, content-production); conversion (page-cro, form-cro, onboarding-cro, signup); channels (ads, ad-creative, social, social-media-analyzer); seo (seo, seo-*, schema-markup, site-architecture); ai-search (aeo, ai-seo, seo-geo)
- Sales and customers (`sales`): selling (prospecting, cold-email, sales-engineer, sales-enablement); customers (customer-success-manager, churn-prevention, customer-research); buying (procurement-optimizer, vendor-management)
- Product management (`product`): strategy (product-strategist, product-discovery, product-manager-toolkit, product-skills); experiments (ab-testing, experiment-designer, product-analytics, saas-metrics-coach); specs (code-to-prd, spec-driven-workflow, spec-driven-development, spec-to-repo); delivery (agile-product-owner, scrum-master, senior-pm, jira-expert)
- Business analysis (`business-analysis`): requirements (business-analyst-agent, requirements-elicitation, requirements-spec-review, technical-spec-writer); process (process-mapper, change-management, business-operations-skills)
- Leadership and strategy (`leadership`): advisors (ceo-advisor, cfo-advisor, cto-advisor, coo-advisor); reviews (*-review); board (board-deck-builder, board-meeting, board-prep, boardroom); strategy (strategic-alignment, competitive-intel, competitive-teardown, intl-expansion)
- Finance and markets (`finance`): analysis (financial-analyst, financial-analyst-master, finance-skills, business-investment-advisor); filings (sec-*); earnings (earnings-*); market-data (stock-*, price-target-*, analyst-estimates, ratings-snapshot); trading (prediction-markets-analysis, kalshi-trading-bot-cli)
- Compliance, risk and legal (`compliance`): security-privacy (gdpr-*, soc2-*, iso27001-audit-prep, isms-audit-expert); ai (eu-ai-act-specialist, ai-act-readiness, iso42001-specialist, aims-audit); medical (fda-*, iso13485-audit-prep, mdr-745-specialist, qms-audit-expert); legal (general-counsel-advisor, gc-review)
- Research and learning (`research`): desk (deep-research, research, dossier, research-summarizer); academic (litreview, grants, patent, writing-lean-proofs); interviews (meeting-analyzer, interview-me, ux-researcher-designer); teaching (syllabus, teach)
- Data and machine learning (`data`): analysis (statistical-analyst, senior-data-scientist, data-quality-auditor); engineering (senior-data-engineer, snowflake-development, sql-database-assistant, universal-scraping-architect); ml (senior-ml-engineer, senior-computer-vision)
- Software engineering (`engineering`): architecture (senior-architect, improve-codebase-architecture, codebase-design, domain-modeling); building (senior-backend, senior-frontend, senior-fullstack, frontend-ui-engineering); review (code-reviewer, code-review-and-quality, pr-review-expert, requesting-code-review); workflow (brainstorming, writing-plans, executing-plans, subagent-driven-development)
- Testing and QA (`testing`): browser (pw, pw-*, webapp-testing, browser-testing-with-devtools); strategy (senior-qa, api-test-suite-builder, mutation-testing, property-based-testing)
- Cloud and DevOps (`devops`): cloud (aws-solution-architect, azure-cloud-architect, gcp-cloud-architect, terraform-patterns); delivery (ci-cd-and-automation, ci-cd-pipeline-builder, senior-devops, shipping-and-launch); reliability (observability-and-instrumentation, observability-designer, slo-architect, chaos-engineering)
- Security (`security`): appsec (senior-security, senior-secops, security-and-hardening, security-guidance); code-audit (codeql, semgrep, semgrep-rule-creator, sarif-parsing); fuzzing (aflpp, libafl, libfuzzer, cargo-fuzz); blockchain (*-vulnerability-scanner, token-integration-analyzer, secure-workflow-guide, crypto-protocol-diagram)
- AI agents and Claude Code (`ai`): agents (agent-designer, multi-agent-patterns, agent-protocol, hosted-agents); prompts (prompt-engineer-toolkit, senior-prompt-engineer, prompt-governance, evaluation); context (context-*, filesystem-context, latent-briefing, slicing-code-context); claude-code (write-a-skill, writing-skills, writing-for-agents, sample-skill)

Installed from github.com/dini-2000/claude-code-tuneup by its setup.sh; that repo's README.md and UPDATE.md say how to update or remove it.
