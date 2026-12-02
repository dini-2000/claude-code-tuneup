# Software engineering

Architecture, building, review and dev workflow: 73 skills in 4 packs. `./setup.sh --pack=engineering` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Architecture, APIs and data models

`./setup.sh --pack=engineering/architecture` adds 13 skills: system design, APIs, databases and migrations.

| Skill | What it does |
|---|---|
| [`api-and-interface-design`](../skills/api-and-interface-design/SKILL.md) | Guides stable API and interface design. |
| [`api-design-reviewer`](../skills/api-design-reviewer/SKILL.md) | Comprehensive REST API design review with automated linting, breaking-change detection, and design scorecards. |
| [`api-designer`](../skills/api-designer/SKILL.md) | Use when designing REST or GraphQL APIs, creating OpenAPI specifications, or planning API architecture. |
| [`codebase-design`](../skills/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. |
| [`database-designer`](../skills/database-designer/SKILL.md) | Use when the user asks to design database schemas, plan data migrations, optimize queries, choose between SQL and NoSQL, or model data relationships. |
| [`deprecation-and-migration`](../skills/deprecation-and-migration/SKILL.md) | Manages deprecation and migration. |
| [`diagramming-code`](../skills/diagramming-code/SKILL.md) | Generates Mermaid diagrams from Trailmark code graphs. |
| [`domain-modeling`](../skills/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. |
| [`improve-codebase-architecture`](../skills/improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. |
| [`migration-architect`](../skills/migration-architect/SKILL.md) | Zero-downtime migration planning, compatibility validation, and rollback strategy generation. |
| [`monorepo-navigator`](../skills/monorepo-navigator/SKILL.md) | Navigate, manage, and optimize monorepos. |
| [`senior-architect`](../skills/senior-architect/SKILL.md) | This skill should be used when the user asks to "design system architecture", "evaluate microservices vs monolith", "create architecture diagrams", "analyze... |
| [`tech-stack-evaluator`](../skills/tech-stack-evaluator/SKILL.md) | Technology stack evaluation and comparison with TCO analysis, security assessment, and ecosystem health scoring. |

## Building and shipping code

`./setup.sh --pack=engineering/building` adds 22 skills: back end, front end, languages, performance and integrations.

| Skill | What it does |
|---|---|
| [`code-simplification`](../skills/code-simplification/SKILL.md) | Simplifies code for clarity. |
| [`code-tour`](../skills/code-tour/SKILL.md) | Use when the user asks to create a CodeTour .tour file — persona-targeted, step-by-step walkthroughs that link to real files and line numbers. |
| [`codebase-onboarding`](../skills/codebase-onboarding/SKILL.md) | Analyze a codebase and generate onboarding documentation for engineers, tech leads, and contractors. |
| [`feature-flags-architect`](../skills/feature-flags-architect/SKILL.md) | Use when adding, retiring, or auditing feature flags. |
| [`focused-fix`](../skills/focused-fix/SKILL.md) | Use when the user asks to fix, debug, or make a specific feature/module/area work end-to-end. |
| [`frontend-ui-engineering`](../skills/frontend-ui-engineering/SKILL.md) | Builds production-quality, accessible, responsive user-facing UIs. |
| [`google-workspace-cli`](../skills/google-workspace-cli/SKILL.md) | Google Workspace administration via the gws CLI (github.com/googleworkspace/cli). |
| [`incremental-implementation`](../skills/incremental-implementation/SKILL.md) | Delivers changes incrementally in thin, verifiable slices. |
| [`karpathy-coder`](../skills/karpathy-coder/SKILL.md) | Use when writing, reviewing, or committing code to enforce Karpathy's 4 coding principles — surface assumptions before coding, keep it simple, make surgical... |
| [`modern-cpp`](../skills/modern-cpp/SKILL.md) | Guides C++ code toward modern idioms (C++20/23/26). |
| [`modern-python`](../skills/modern-python/SKILL.md) | Configures Python projects with modern tooling (uv, ruff, ty). |
| [`ms365-tenant-manager`](../skills/ms365-tenant-manager/SKILL.md) | Microsoft 365 tenant administration for Global Administrators. |
| [`onboard`](../skills/onboard/SKILL.md) | /onboard — Founder interview that populates ~/.claude/company-context.md using the canonical 7-dimension cs-onboard schema. |
| [`open-sourcing`](../skills/open-sourcing/SKILL.md) | This skill should be used when the user asks to "open source this project", "prepare this repository for public release", "make this repo public", "check... |
| [`performance-optimization`](../skills/performance-optimization/SKILL.md) | Optimizes application performance across frontend, backend, queries, and databases. |
| [`performance-profiler`](../skills/performance-profiler/SKILL.md) | Systematic performance profiling for Node.js, Python, and Go applications. |
| [`saas-scaffolder`](../skills/saas-scaffolder/SKILL.md) | Generates complete, production-ready SaaS project boilerplate including authentication, database schemas, billing integration, API routes, and a working... |
| [`senior-backend`](../skills/senior-backend/SKILL.md) | Designs and implements backend systems including REST APIs, microservices, database architectures, authentication flows, and security hardening. |
| [`senior-frontend`](../skills/senior-frontend/SKILL.md) | Frontend development skill for React, Next.js, TypeScript, and Tailwind CSS applications. |
| [`senior-fullstack`](../skills/senior-fullstack/SKILL.md) | Fullstack development toolkit with project scaffolding for Next.js, FastAPI, MERN, and Django stacks, code quality analysis with security and complexity... |
| [`stripe-integration-expert`](../skills/stripe-integration-expert/SKILL.md) | Production-grade Stripe integrations: subscriptions with trials and proration, one-time payments, usage-based billing, checkout sessions, idempotent webhook... |
| [`zero-hallucination-coder`](../skills/zero-hallucination-coder/SKILL.md) | Runs a disciplined Discuss -> Map -> Decompose -> Execute -> Verify loop that grounds code in verified structure — no invented APIs, no assumed imports, no... |

## Code review and quality

`./setup.sh --pack=engineering/review` adds 12 skills: reviews, second opinions, tech debt and release gates.

| Skill | What it does |
|---|---|
| [`adversarial-reviewer`](../skills/adversarial-reviewer/SKILL.md) | Adversarial code review that breaks the self-review monoculture. |
| [`code-maturity-assessor`](../skills/code-maturity-assessor/SKILL.md) | Systematic code maturity assessment using Trail of Bits' 9-category framework. |
| [`code-review-and-quality`](../skills/code-review-and-quality/SKILL.md) | Conducts multi-axis code review. |
| [`code-reviewer`](../skills/code-reviewer/SKILL.md) | Code review automation for TypeScript, JavaScript, Python, Go, Swift, Kotlin, C#, .NET, Java, C, C++, Rust, Ruby, PHP, and Dart/Flutter. |
| [`pr-review-expert`](../skills/pr-review-expert/SKILL.md) | Use when the user asks to review pull requests, analyze code changes, check for security issues in PRs, or assess code quality of diffs. |
| [`receiving-code-review`](../skills/receiving-code-review/SKILL.md) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical... |
| [`requesting-code-review`](../skills/requesting-code-review/SKILL.md) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| [`review-walkthrough`](../skills/review-walkthrough/SKILL.md) | Generates an interactive HTML walkthrough for reviewing code changes. |
| [`second-opinion`](../skills/second-opinion/SKILL.md) | Gets independent code reviews from Codex or Antigravity for uncommitted changes, branch diffs, and commits. |
| [`ship-gate`](../skills/ship-gate/SKILL.md) | Pre-production audit that scans a codebase for security, database, deployment, code quality, AI/LLM, dependency, frontend, and observability issues. |
| [`tech-debt-tracker`](../skills/tech-debt-tracker/SKILL.md) | Scan codebases for technical debt, score severity, track trends, and generate prioritized remediation plans. |
| [`wait-what`](../skills/wait-what/SKILL.md) | Stop. |

## Planning, debugging and git

`./setup.sh --pack=engineering/workflow` adds 26 skills: plans, TDD, debugging, git worktrees and changelogs. It also puts `test-driven-development` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`brainstorming`](../skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. |
| [`changelog-generator`](../skills/changelog-generator/SKILL.md) | Produce consistent, auditable release notes from Conventional Commits. |
| [`constraint-driven-development`](../skills/constraint-driven-development/SKILL.md) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. |
| [`debugging-and-error-recovery`](../skills/debugging-and-error-recovery/SKILL.md) | Guides systematic root-cause debugging. |
| [`diagnosing-bugs`](../skills/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. |
| [`documentation-and-adrs`](../skills/documentation-and-adrs/SKILL.md) | Records decisions and documentation. |
| [`doubt-driven-development`](../skills/doubt-driven-development/SKILL.md) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. |
| [`execute`](../skills/execute/SKILL.md) | /execute <decision> — Generate a 90-day execution plan with weekly milestones, DRIs, and check-in cadence from an approved decision. |
| [`executing-plans`](../skills/executing-plans/SKILL.md) | Use when you have a written implementation plan to execute in a separate session with review checkpoints |
| [`finishing-a-development-branch`](../skills/finishing-a-development-branch/SKILL.md) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work - guides completion of development work by presenting... |
| [`freeze`](../skills/freeze/SKILL.md) | /freeze <decision> <days> — Lock a strategic decision for a cooldown period to prevent impulse reversal. |
| [`git-workflow-and-versioning`](../skills/git-workflow-and-versioning/SKILL.md) | Structures git workflow practices. |
| [`git-worktree-manager`](../skills/git-worktree-manager/SKILL.md) | Run parallel feature work safely with Git worktrees. |
| [`github-triage`](../skills/github-triage/SKILL.md) | Triages a repository's open GitHub issues and pull requests via the gh CLI. |
| [`pr`](../skills/pr/SKILL.md) | Use when writing a PR body. |
| [`reflect`](../skills/reflect/SKILL.md) | Mid-conversation reflection skill that pauses execution and zooms out from detail-mode to honestly reassess direction, assumptions, and bias. |
| [`retro`](../skills/retro/SKILL.md) | Conduct a retrospective on a coding session. |
| [`setup-pre-commit`](../skills/setup-pre-commit/SKILL.md) | Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. |
| [`source-driven-development`](../skills/source-driven-development/SKILL.md) | Grounds every implementation decision in official documentation. |
| [`subagent-driven-development`](../skills/subagent-driven-development/SKILL.md) | Use when executing implementation plans with independent tasks in the current session |
| [`systematic-debugging`](../skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`tdd-guide`](../skills/tdd-guide/SKILL.md) | Test-driven development skill for writing unit tests, generating test fixtures and mocks, analyzing coverage gaps, and guiding red-green-refactor workflows... |
| [`test-driven-development`](../skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| [`using-git-worktrees`](../skills/using-git-worktrees/SKILL.md) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via... |
| [`verification-before-completion`](../skills/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output... |
| [`writing-plans`](../skills/writing-plans/SKILL.md) | Use when you have a spec or requirements for a multi-step task, before touching code |
