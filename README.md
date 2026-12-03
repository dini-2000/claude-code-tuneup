<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <img src="assets/hero-light.png" alt="Claude Code Tune-up, an independent project, not made by Anthropic. Claude Code for everyday work, tuned to yours. Tell Claude what you do and it installs the skills for that work, from 596 in 16 domains. Below, a mixing desk lights one lamp for each skill: writing 24, design 23, marketing 78, sales 18, product 27, analysis 7, leadership 59, finance 68, compliance 29, research 15, data 9, engineering 73, testing 15, DevOps 20, security 67 and AI agents 63, beside a skill-router knob that finds the right one.">
</picture>

# Claude Code Tune-up

Claude Code is known as a coding tool, and it works as well for reports, decks, research and analysis. The tune-up sets it up for that everyday work. Tell Claude what you do and it installs 13 essentials that any work uses, plus the skills for your kind of work, from 596 in 16 domains. Every skill is indexed on your computer, so a search of about 200 tokens finds the right one for each task. Hooks run the same checks in every session, and your work stays in plain files on your own computer.

The skills come from 20 open-source collections, this one among them, and each keeps its author's licence and credit (see [Credits](#credits)).

> [!NOTE]
> **Disclaimer:** this is an independent project, not made or endorsed by Anthropic. Claude and Claude Code are Anthropic's products.

## Quick start

Paste this into Claude Code (the terminal, the desktop app's Code tab or an IDE extension):

```text
Install the Claude Code Tune-up from https://github.com/dini-2000/claude-code-tuneup for my kind of work. Follow its INSTALL.md.
```

Claude asks what work you do, suggests the essentials plus the packs that fit, and runs the install once you agree. To do it yourself:

```bash
git clone https://github.com/dini-2000/claude-code-tuneup.git
cd claude-code-tuneup
./setup.sh
```

`setup.sh` asks whether to install the 13 essentials (with any of the [packs](#packs) added) or all 596 skills, and which settings to turn on. Restart Claude Code afterwards. [Install](#install) covers Windows and the desktop app.

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.png">
  <img src="assets/flow-light.png" alt="How it works, in three steps. One, tell Claude your work: you say you run marketing for a small software company, and Claude offers the 13 essentials plus the marketing domain, 78 skills. Two, it installs what fits: 13 essentials plus 78 marketing skills, 91 installed, 7 always on and 84 on call. Three, each task finds its skill: a search for writing copy for a pricing page puts copywriting first, then copy-editing, with the best match covering 100% of the terms, and Claude reads copywriting and follows it.">
</picture>

The numbers come from a real install. The marketer gets 91 skills: the 13 essentials and the 78 in the marketing domain. Seven sit in Claude's skill list in every session, the six always-on essentials plus `copywriting`, which the marketing content pack keeps on. The other 84 cost no context until a task calls for one, and step 3 is the search's actual output for that task.

## The essentials

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/essentials-dark.png">
  <img src="assets/essentials-light.png" alt="13 skills that any work uses, drawn as guitar pedals. Six have their lamp lit and are always on: skill-router finds the right skill for each task; stop-slop takes AI tells out of writing; verification-before-completion checks work before calling it done; systematic-debugging finds the cause before fixing a bug; context-optimization keeps context lean so limits last; routine lowers effort for mechanical steps. Seven are unlit and on call, with no context used until a task needs one: grill-me questions a plan until it holds up; deep-research researches across many sources; research-summarizer summarizes papers and reports; doc-coauthoring drafts documents with you; agent-handover keeps long work resumable; context-audit trims what loads every session; write-a-skill turns a workflow into a skill. Packs add the skills for your kind of work, on call like these seven.">
</picture>

Every install starts with these 13. The six always-on skills sit in Claude's skill list, so Claude uses them without a search. The seven on call cost no context until a task needs one, and you can run any of them as `/name`. If you write code, add the `developer` pack, 16 skills for planning, building, reviewing and testing code. To change what the essentials hold, edit [`essentials.txt`](essentials.txt) before running `setup.sh`.

## Tuned to your work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/packs-dark.png">
  <img src="assets/packs-light.png" alt="Packs for the work you do: 16 domains and 58 packs, take a whole domain or one part of it. Sixteen colour tiles give each domain its skill count and its parts: writing 24, design 23, marketing 78, sales 18, product 27, business analysis 7, leadership 59, finance 68, compliance 29, research 15, data 9, engineering 73, testing 15, DevOps 20, security 67, and AI agents and Claude Code 63. Every pack comes with the 13 essentials.">
</picture>

The 596 skills sit in 16 domains and 58 packs, one pack per kind of task, such as `marketing/seo` or `finance/filings`. Three role packs gather the skills for one job from several domains: `developer` for people who write code, `ba` for business analysts and `technical-ba` to go with it. When Claude installs the tune-up, it asks what work you do and suggests the 13 essentials plus the packs that fit. `./setup.sh --list` prints the whole menu, and [packs/](packs/README.md) lists every skill in each pack.

<img src="assets/tune-mix.gif" alt="An animation titled Your work sets the mix. Seven people say what they do, such as: I run marketing for a small software company. For each one it shows the setup command, the number of skills installed (91, 27, 40, 46, 61, 29 and 596), how many stay on and how many are on call, and a mixing desk with those skills lit by domain.">

Every count in the animation comes from a real `setup.sh` run.

Some packs also keep one skill always on, because their work needs it in the middle of a task or in a quick follow-up, where Claude doesn't search. `marketing/content` keeps `copywriting` on, for instance, and `developer` keeps `test-driven-development` on. Each adds about 20 to 200 tokens, so the essentials and two packs keep at most eight skills in Claude's list, under 1,000 tokens. [`always-on.txt`](always-on.txt) holds the list.

## Every skill within reach

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/search-dark.png">
  <img src="assets/search-light.png" alt="Every skill, one search away. An arch of 595 lights, one for each skill in the index, coloured by domain. The index costs 0 tokens until a search, and each search costs about 200. Left, installed, so Claude loads it: a search for writing copy for a pricing page lists copywriting, then copy-editing, and the best match covers 100% of the terms. Right, not installed, so Claude asks first: a search for preparing for a SOC 2 audit finds a best match covering 14% of the terms and names soc2-compliance, in the compliance/security-privacy pack, as closer.">
</picture>

At the start of each substantive task, such as research, an analysis, a document or a build, Claude runs one search with three to six key terms. The search ranks the skill index on your computer in about a tenth of a second and prints the closest installed skills, and Claude reads the one that fits. When a skill you didn't install fits better, the search names it and its pack, and Claude asks you before adding the pack. Follow-ups, quick questions and chores skip the search. [How the skill search works](#how-the-skill-search-works) has the details.

## What you get

### Plain writing

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/writing-dark.png">
  <img src="assets/writing-light.png" alt="Noise in, plain words out. On the left, a spiky wave and a 29-word paragraph with seven marked tells and no numbers, from a stock opener to a list of three by reflex. A stop-slop knob sits between. On the right, a smooth wave and 23 plain words with three numbers and no tells.">
</picture>

The stop-slop skill lists the patterns that make text read as machine-written. Its setting loads the quick checks at the start of each session, reminds Claude to run them when a prompt asks for prose, and lints the Markdown, HTML and text files Claude saves, naming each tell it finds. It leaves Claude's own notes, such as `CLAUDE.md`, alone.

### Checks that always run

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/session-dark.png">
  <img src="assets/session-light.png" alt="Checks that always run, drawn as a step sequencer: the stop-slop reminder on a prompt at 09:02, a skill search at 09:03, the lint naming three tells in a saved file at 09:18, the download guard denying curl -o at 09:26, and the save reminder near compaction at 09:41, each with the text it printed. Four are hooks, and the skill search is a rule Claude follows.">
</picture>

Each step above is real output from the tune-up. The skill search comes from the `CLAUDE.md` block and the rest are hooks, which `settings/install.py` turns on and off without touching your own `settings.json` entries.

### Work that survives limits

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/handover-dark.png">
  <img src="assets/handover-light.png" alt="Work that survives limits. A cassette whose label lists a project folder: CLAUDE.md, IN PROGRESS.md, NOTES.md, a deck folder, source, build and old, with git push as its backup. Beside it, record, stop and play buttons stand for three moments: usage runs high, cut off, picked up.">
</picture>

The agent-handover skill sets out these files, when to update them and how a fresh session picks up. The save-before-limit setting asks Claude to bring `IN PROGRESS.md` up to date as the chat nears compaction and, in the desktop app, at 90% and 97% of a usage limit. When a limit ends a turn, it still adds a dated line to the file, so the next session knows where the work stopped.

The skill also comes with two scripts for your AI to fit to your own folders: `handover.py` shows every project's unfinished work at the start of each session and points a session that follows a `/clear` at the right files, and `backup.py` keeps the workspace in a private git repository, checking for secrets before each commit. [The setup guide](skills/agent-handover/setup.md) takes your AI through it step by step.

### Decks, documents and graphics

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kit-dark.png">
  <img src="assets/kit-light.png" alt="Sample output from the kit: slides in four themes, a poster, a proposal cover, a report cover and a report summary page.">
</picture>

The decks-docs-graphics skill builds slide decks, paged documents and graphics in 60 themes, or in one made from your own logo or brand guide. A deck comes as one HTML file with PDF and PowerPoint copies, a document as a PDF with an optional Word copy, and a graphic as PNG, JPG or a print PDF. [More on the kit](#decks-docs-and-graphics).

## Claude Code or Cowork?

If you use Cowork, Claude Code runs the same kind of agent. Anthropic says Cowork "uses the same agentic architecture that powers Claude Code, with no terminal required" ([Cowork guide](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)). Claude Code lets you shape that agent and decide what it spends, through files on your own computer. Its docs describe these controls, and the tune-up uses each one:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/controls-dark.png">
  <img src="assets/controls-light.png" alt="Four controls, set for your work, drawn as four knobs. CLAUDE.md, about 650 tokens of working rules read in every conversation. Hooks, the checks you pick: plain writing, a progress save before a limit, safer downloads. Skill loading, 6 on and the rest on call until a search of about 200 tokens finds one. Effort, down to medium when the routine skill sees only notes, renames and commits left.">
</picture>

| Control | What Claude Code's docs say | What the tune-up does with it |
|---|---|---|
| [`CLAUDE.md`](https://code.claude.com/docs/en/features-overview) | Loaded into every conversation, and set for all your work, for one project or by an admin | Adds about 650 tokens of working rules, such as searching for the right skill before a task and keeping tool output small |
| [Hooks](https://code.claude.com/docs/en/hooks) | Run a script, an HTTP request, a prompt or a subagent on more than 30 events, such as a session starting, a tool about to run or a chat about to compact. The docs [recommend a hook](https://code.claude.com/docs/en/features-overview) for any rule that can't be skipped | Runs the checks you pick at install: plain writing and a progress save before a limit, plus optional checks on dictated prompts, security mistakes and downloads |
| [Skill loading](https://code.claude.com/docs/en/skills) | With `disable-model-invocation: true`, a skill's description stays out of Claude's context | Keeps 6 essentials always on (a pack can add one more) and the rest on call, found by a search of about 200 tokens |
| [Effort](https://code.claude.com/docs/en/skills) | A skill's `effort` field sets Claude's effort level until the turn ends | `routine` drops effort to medium once only mechanical steps are left |

The docs describe more ways to shape Claude Code and keep it lean, such as rules that load only for matching files, subagents that work in their own context and hand back a summary, output styles and plugins ([features](https://code.claude.com/docs/en/features-overview)), and permission rules ([settings](https://code.claude.com/docs/en/settings)). Claude Code runs in the terminal, the desktop app, VS Code, JetBrains IDEs, the web and CI pipelines, on macOS, Linux and Windows ([overview](https://code.claude.com/docs/en/overview)).

Claude Code also works in a folder on your own computer, which suits a report, a deck or a research project as well as it suits code.

- Your work is a folder of plain files: drafts, sources, the scripts that build each output, and notes. Any editor opens them, git keeps their history, and your usual backup covers them.
- Any session can pick up the work. A `CLAUDE.md` in each project says what the work is, what was decided and how to rebuild it, and `IN PROGRESS.md` says where the current task stands. A new session, a second account or another AI tool reads the same files and carries on.
- Scripts give the same result each run. A deck or a chart built from a script comes out the same way next week, so a fix stays fixed.
- The outputs are real PDF, PowerPoint and Word files, made by tools on your machine. Claude can render each one to images and look at every page before you open it.

Cowork suits you if you'd rather start without setting anything up. It runs in the Claude app on the web, desktop and mobile, and runs its tasks in an isolated environment on Anthropic's servers ([Cowork guide](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)). Its projects keep their own instructions, memory and scheduled tasks ([projects](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork)), and its plugins bundle skills, connectors and sub-agents ([Cowork guide](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)). On Team and Enterprise plans, admins can control tool permissions by department ([Cowork page](https://claude.com/product/cowork)). The tune-up's rules, hooks and skills live in `~/.claude`, so they apply where Claude Code runs on your computer: the terminal, the desktop app's Code tab and the IDE extensions.

<sub>Checked against Anthropic's pages on 2 December 2026. Both products change often, so the linked pages have the latest.</sub>

## Spend less of your limit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/budget-dark.png">
  <img src="assets/budget-light.png" alt="6 on the list, 590 on call. Three light meters, one light for 200 tokens: listing the descriptions of all 596 skills takes about 60,000 tokens, the room Claude Code gives them is 2,000, 1% of a 200,000-token window, and the six the tune-up lists take about 430. Below, five knobs: 0 for the index until a search, about 200 for one skill search, about 400 for the stop-slop checks at session start, about 430 for the six always-on skills and about 650 for the working rules in CLAUDE.md.">
</picture>

- `routine` drops Claude's effort to medium for the rest of a turn once only mechanical steps are left, such as notes, renames and commits. It is one of the six always-on skills, so Claude calls it without being asked.
- `context-audit` measures what loads into every session (`CLAUDE.md` files, the memory index, connectors and their tools), moves history to `NOTES.md` word for word, shortens the memory index and suggests connectors to turn off. Ask for it when chats compact early or use up limits fast.
- The `CLAUDE.md` block asks Claude to search before reading, read only the part of a large file it needs and keep tool output small.
- The tune-up itself costs about 1,100 tokens a session: about 430 for the six always-on skills and about 650 for the `CLAUDE.md` block. A pack's always-on skill adds about 20 to 200 tokens, the stop-slop setting about 400 at session start and about 100 on each prompt that asks for writing, and a skill search about 200 per task.

---

## Install

**New to the command line?** Open the Claude Code desktop app (the Code tab in the Claude app) and paste the line from [Quick start](#quick-start). Claude follows [INSTALL.md](INSTALL.md): it asks about your work, suggests the packs that fit and runs the steps below, asking before each command.

To install it yourself, follow the steps for your computer. Every command on this page runs in Terminal on a Mac or in Git Bash on Windows.

### Mac

Open Terminal (press Cmd+Space, type Terminal and press Return), then run:

```bash
git clone https://github.com/dini-2000/claude-code-tuneup.git
cd claude-code-tuneup && ./setup.sh
```

If macOS offers to install the command line developer tools, click Install, wait for it to finish and run the two lines again. The tools include Git and Python 3, which `setup.sh` needs.

### Windows

1. Install [Git for Windows](https://git-scm.com/downloads/win), which includes Git Bash, and [Python 3](https://www.python.org/downloads/windows/). In the Python installer, tick "Add python.exe to PATH" before you click Install.
2. Open Git Bash from the Start menu, then run:

```bash
git clone https://github.com/dini-2000/claude-code-tuneup.git
cd claude-code-tuneup && ./setup.sh
```

`setup.sh` finds Python as `python3`, `python` or `py -3`. Where this page says `python3`, use whichever of those works on your computer.

### Choosing what to install

`setup.sh` asks two questions: the essentials (with any packs you name) or every skill, and which settings to turn on. It copies the skills into `~/.claude/skills` next to any you already have. To answer up front, pass flags:

```bash
./setup.sh --list                                   # every pack, and how much of each is installed
./setup.sh --essentials --settings=essentials
./setup.sh --pack=developer --settings=essentials   # the essentials plus the coding skills
./setup.sh --pack=marketing --settings=essentials   # a whole domain
./setup.sh --pack=marketing/seo,finance/filings     # single packs, with commas between them
./setup.sh --pack=ba --skill=copywriting            # a role pack plus one skill, by its folder name
./setup.sh --all --settings=all
```

Already running an older copy of this collection? Follow [UPDATE.md](UPDATE.md): it removes the skills that were dropped and the per-prompt hooks older copies installed.

Restart Claude Code, then check that the skill search works:

```bash
python3 ~/.claude/skills/skill-router/find.py "summarize a research paper"   # research-summarizer first
python3 ~/.claude/skills/skill-router/find.py "make a slide deck"            # decks-docs-graphics, installed or named with its pack
```

### What `setup.sh` does

- Copies the skills you chose into `~/.claude/skills` and trims the skill index to match. The catalog keeps the whole collection, so the skill search can name a pack that would fit a task, and Claude asks before adding it.
- Keeps the always-on skill of each pack you install in Claude's skill list (the pairs are in `always-on.txt`) and records it in `~/.claude/tuneup-always-on.txt`. To put that skill back on call, change its `on` to `off` there and run `setup.sh` again; updates keep the choice.
- Writes a block into `~/.claude/CLAUDE.md` between markers: short writing rules, token-saving rules, and a pointer to the on-demand skills. `--no-rules` keeps only the pointer.
- Turns on the settings you chose, after backing up `~/.claude/settings.json`, and copies their scripts to `~/.claude/hooks/claude-code-tuneup`.
- Removes the per-prompt hooks that older copies added.
- Downloads nothing. `--with-massgen` is the one optional extra; `--uninstall` removes the block and the hooks.

---

## Packs

Every skill sits in one pack, and the packs group into 16 domains. A domain's name adds all of its packs, and `<domain>/<pack>` adds one of them. Type names at `setup.sh`'s first question, with commas between them, or pass them as a flag. Every install keeps the essentials.

```bash
./setup.sh --pack=finance
./setup.sh --pack=writing,design/ui
```

| Domain | Packs (skills) | Total |
|---|---|---|
| [writing](packs/writing.md) | prose 11, decks 3, notes 10 | 24 |
| [design](packs/design.md) | ui 12, graphics 7, video 4 | 23 |
| [marketing](packs/marketing.md) | strategy 24, content 12, conversion 6, channels 8, seo 25, ai-search 3 | 78 |
| [sales](packs/sales.md) | selling 13, customers 3, buying 2 | 18 |
| [product](packs/product.md) | strategy 8, experiments 4, specs 6, delivery 9 | 27 |
| [business-analysis](packs/business-analysis.md) | requirements 4, process 3 | 7 |
| [leadership](packs/leadership.md) | advisors 18, reviews 14, board 4, strategy 23 | 59 |
| [finance](packs/finance.md) | analysis 6, filings 14, earnings 13, market-data 33, trading 2 | 68 |
| [compliance](packs/compliance.md) | security-privacy 10, ai 4, medical 13, legal 2 | 29 |
| [research](packs/research.md) | desk 6, academic 4, interviews 3, teaching 2 | 15 |
| [data](packs/data.md) | analysis 3, engineering 4, ml 2 | 9 |
| [engineering](packs/engineering.md) | architecture 13, building 22, review 12, workflow 26 | 73 |
| [testing](packs/testing.md) | browser 11, strategy 4 | 15 |
| [devops](packs/devops.md) | cloud 7, delivery 4, reliability 9 | 20 |
| [security](packs/security.md) | appsec 19, code-audit 25, fuzzing 14, blockchain 9 | 67 |
| [ai](packs/ai.md) | agents 32, prompts 7, context 14, claude-code 10 | 63 |

Each domain's page in [`packs/`](packs/README.md) lists its skills pack by pack. Three role packs gather the skills for one job from several domains:

| Pack | Skills |
|---|---|
| `developer`: planning, building, reviewing and testing code | `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `using-git-worktrees`, `test-driven-development`, `finishing-a-development-branch`, `requesting-code-review`, `receiving-code-review`, `code-reviewer`, `karpathy-coder`, `focused-fix`, `codebase-onboarding`, `frontend-design`, `webapp-testing`, `mcp-builder` |
| `ba`: business analysis | `business-analyst-agent`, `requirements-elicitation`, `requirements-spec-review`, `product-manager-toolkit`, `agile-product-owner`, `process-mapper`, `business-operations-skills`, `senior-pm`, `challenge`, `rfp-responder`, `contract-and-proposal-writer`, `jira-expert`, `confluence-expert`, `atlassian-templates` |
| `technical-ba`: specifications, APIs, data and architecture, meant to go with `ba` | `technical-spec-writer`, `spec-driven-workflow`, `code-to-prd`, `api-designer`, `api-and-interface-design`, `api-design-reviewer`, `database-designer`, `sql-database-assistant`, `data-quality-auditor`, `senior-architect` |

Each role pack is a text file in [`packs/`](packs/) with one skill folder per line. To make your own, add a `.txt` file there named with letters, digits, hyphens or underscores, and `setup.sh` takes it by that name.

Some packs keep one skill always on, as [Tuned to your work](#tuned-to-your-work) explains, and [packs/README.md](packs/README.md#always-on-by-pack) lists them. The full install adds all 596 skills, among them Decks, Docs and Graphics, and [`skills/skill-router/INDEX.md`](skills/skill-router/INDEX.md) lists them all by domain and pack.

## Decks, Docs and Graphics

`skills/decks-docs-graphics` is a design kit made for the tune-up. It builds slide decks, paged PDF documents and graphics in 60 themes, or in a theme made from your own logo, brand guide or PowerPoint template. A deck comes out as one HTML file with its PDF and an editable PowerPoint that matches it slide for slide. Documents (reports, proposals, letters, CVs, invoices, newsletters) come out as print-quality PDFs, with a CMYK PDF/X-4 copy for a print shop and an editable Word copy when you want one. Graphics (social posts, banners, posters, invitations, business cards) come out as PNG, JPG and PDF at each platform's size. A style picker in the browser lets you compare themes before you choose. Before a file goes out, the kit checks it where it will be opened: in PowerPoint or Word on a Mac, or, once you connect Claude to Google Drive, in Google Slides, Docs or Sheets, using one test folder in your Drive.

A full install includes it. The essentials leave it out, since its fonts, flags and maps make it about 67 MB; to add it on its own, copy `skills/decks-docs-graphics` into `~/.claude/skills`, or clone [its own repository](https://github.com/dini-2000/decks-docs-graphics) there. It needs Python 3 with `pymupdf`, `python-pptx` and `Pillow`, and Google Chrome, Chromium or Edge; LibreOffice is optional, for the PowerPoint and Word checks. Run `python3 tools/selftest.py --quick` from its folder once to check it works on your computer. Then call it as `/decks-docs-graphics`, or ask for a deck, report or poster: the skill search lists it among the closest matches. [Its README](skills/decks-docs-graphics/README.md) lists every tool, theme and known limit.

## Settings

Hooks that run in every session. [`settings/README.md`](settings/README.md) explains each one and how to turn it on or off.

| Setting | Tier | What it does |
|---|---|---|
| `stop-slop` | essential | Keeps Claude's writing plain: the stop-slop checks at session start, a reminder on writing requests, and a lint on the prose files Claude saves. |
| `save-before-limit` | essential | Asks Claude to bring `IN PROGRESS.md` up to date before the chat is compacted or a usage limit ends the session. |
| `dictation-check` | optional | Flags prompts that read as speech-to-text, so Claude reads them for intent and checks the words a mishearing would change. |
| `security-guidance` | optional | Stops an edit the first time it brings in one of 12 common security mistakes. Needs the `security-guidance` skill. |
| `download-guard` | optional | Sends Claude's downloads and installs through `safe_get.py`, which checks fingerprints, quarantines and screens each file before use. Built and tested on macOS. |

---

## How the skill search works

Claude Code puts every installed skill's name in Claude's context, with as many descriptions as fit in 1% of the context window; when they don't all fit, it drops the descriptions of the skills used least ([Claude Code docs](https://code.claude.com/docs/en/skills)). The descriptions of all 596 skills come to about 239,000 characters, about 60,000 tokens at four characters a token, while 1% of a 200,000-token window is 2,000 tokens. So in a plain folder of these skills, most would show as bare names, which give Claude little to choose by. The tune-up works the other way round.

**1. A short list of always-on skills.** `skill-router`, `stop-slop`, `context-optimization`, `systematic-debugging`, `verification-before-completion` and `routine` keep their names and descriptions in the list, about 430 tokens in all, and some packs add one skill each. Every other skill carries `disable-model-invocation: true`, which takes it out of Claude's context altogether; you can still run any of them as `/name`. The `CLAUDE.md` block adds about 650 tokens of writing and token rules that apply to every reply, and the rule for the skill search below.

**2. A brief search per task, about 200 tokens.** At the start of a substantive task (research, analysis, a document, deck or build), the block asks Claude to run `skill-router/find.py` with three to six key terms, batched with its first tool calls. The script ranks the catalog on your machine in about a tenth of a second and prints the five closest skills and how much of the task the best one covers. It knows 32 common work acronyms, such as BRD, FRS, UAT and RFP, in both forms, so "review an FRS" also finds a skill whose description says "functional requirements specification". Below 45% it says no skill covers the task, and Claude carries on without one unless a skill's method clearly helps. Follow-ups, quick questions and chores skip the search.

**3. The index, read only when needed.** `skill-router/catalog.tsv` holds one line per skill, for `find.py` to rank and for grep. `skill-router/INDEX.md` groups the skills by area and lists each one's section headings.

To put another skill in Claude's list, delete the `disable-model-invocation: true` line from its `SKILL.md` in `~/.claude/skills`. `setup.sh` copies skills afresh, so do it again after an update. Keep that set small, since each listed skill costs context in every session.

---

## What differs from the sources

`_build/build_pack.py` builds the tree and checks its own work.

- **Missing files restored.** The source collections often shipped a skill's `SKILL.md` without the scripts, references and assets it names. This repo adds 2,191 of those files, each taken from the skill's own upstream repo at the commit its text was written against, checked against git's hash and screened for malware. [`_build/vendor/MANIFEST.tsv`](_build/vendor/MANIFEST.tsv) lists every one with its source, along with the files of the collections taken whole. No skill points at a file that isn't there.
- **Two families and a hook restored whole.** The `agenthub` family (parallel agents working in git worktrees) and the `autoresearch` family (an experiment loop that keeps what improves a metric) come straight from upstream, along with `security-guidance`. Their `/hub:x` and `/ar:x` commands are installed as `/hub-x` and `/ar-x`, so none replaces a Claude Code command. Upstream's `run_experiment.py` hard-resets whatever branch is checked out after a failed run; the copy here first checks that it is on an `autoresearch/` branch with every tracked change committed.
- **Three collections taken whole.** 14 skills from `mattpocock/skills`, 23 from `addyosmani/agent-skills` and 69 from `trailofbits/skills` come unchanged from upstream at pinned commits, screened like the rest. Trail of Bits' plugin-level files that some of its skills need (agent prompts, the `ct_analyzer` package, a README) sit inside those skills, and `differential-review`, `sharp-edges` and `dimensional-analysis` run their agents as general-purpose subagents when Trail of Bits' plugin isn't installed.
- **No skill pre-approves tools.** The build removes `allowed-tools` from every skill's frontmatter, so Claude Code asks you before a skill runs commands, as it would for any other task.
- **Business analysis skills added.** `business-analyst-agent` from `devfolorunso/business-analyst-agent-skill`, `requirements-elicitation` from `rsmdt/the-startup`, `technical-spec-writer` from `takusaotome/claude-skills-library` and `api-designer` from `Jeffallan/claude-skills` come from upstream at pinned commits, screened like the rest. `requirements-spec-review`, a review of requirements documents before they are signed off, with a script that counts requirement IDs, placeholders and vague terms, is written here.
- **Agent files added.** 25 skills link to agent definitions (`agents/cs-*.md`) that never came with them. They are here, unchanged from upstream.
- **Fixes**, each listed with its base commit in [`_build/fixes/SOURCES.md`](_build/fixes/SOURCES.md): `banner-design`, `brand`, `design-system` and `epic-design` completed with the helpers their texts describe, and links to omitted skills replaced in `executing-plans`, `demo-video`, `full-page-screenshot`, `universal-scraping-architect` and `engineering-advanced-skills`, and links that pointed outside their skill fixed in `performance-optimization`, `security-and-hardening` and `yara-rule-authoring`. `business-analyst-agent` has facts in its reference files corrected against their sources, `technical-spec-writer` is in English throughout, and `api-designer` asks before its npx steps, which download from npm.
- **15 skills omitted**, each with its reason in [`_build/omitted.tsv`](_build/omitted.tsv): stale copies of Anthropic's `docx`, `pdf`, `pptx`, `xlsx` and `skill-creator` (install Anthropic's maintained versions instead); an outdated `claude-api`; the six-skill self-improving family, which rewrites `MEMORY.md` and `CLAUDE.md` in competition with Claude Code's own memory; `using-superpowers`, which tells Claude it has no choice but to invoke a skill; and `notebooklm` and `browser-automation`, which rely on hiding automation from websites. A further 40 skills from the three collections taken whole were left out, with reasons in the same file: names that would replace Claude Code commands or skills already here, near-duplicates, skills that only work through their plugin's agents, commands or hooks, a Dockerfile that pipes install scripts into bash, and a few too narrow for a general collection.
- **41 duplicates dropped**: 12 byte-identical copies, and 29 pairs doing the same job with the fuller one kept, such as `seo-local` over `local-seo-manager`. Skills that only sit near each other, like `pw` and its sub-commands, stay.
- **`stop-slop` completed** with its reference files and MIT licence from `hardikpandya/stop-slop`, plus one fix: an example used an em dash, which the skill itself bans.
- **9 Playwright commands renamed** `pw-*`, since `init` and `review` would otherwise replace `/init` and `/review`.
- **Frontmatter repaired.** 12 descriptions held an unquoted `": "`, which is invalid YAML, and Claude Code ends frontmatter at the first `---` even inside a quoted value. The build quotes the first and refuses to ship the second.
- **`disable-model-invocation: true`** on every skill except the six always-on essentials (`setup.sh` takes it off the always-on skill of each pack you install), and cross-references rewritten for the renamed commands.

### Good to know

- 13 skills save notes under `~/.claude`. The catalog flags them as `saves-to-~/.claude`.
- Some skills need an API key or a paid data source (the `sec-*` and `earnings-*` families use Octagon, for instance), and some scripts need Node.js, `uv` or tools such as Semgrep and CodeQL. Each skill says so.
- This is for Claude Code: the CLI, the desktop app's Code tab and the IDE extensions. The hooks, the `CLAUDE.md` block and the skill search need a local folder, which claude.ai chat doesn't have.
- Skills are heuristics written for the average case. The router and the `CLAUDE.md` block both tell Claude to adapt or skip one when its own approach is better, and never to let a skill override your instructions.

---

## Optional extra: massgen

`setup.sh` describes this and installs nothing unless you ask:

> massgen (PyPI: `massgen`) is a third-party CLI that runs several LLM agents in parallel on one problem and reconciles their answers. It needs Python 3.11 or newer and your own API keys for the providers it calls (OpenAI, Anthropic, Gemini, xAI and others), billed separately from any Claude subscription. Claude Code's own subagents cover most of the same ground.

```bash
./setup.sh --with-massgen
```

## Updating

```bash
cd claude-code-tuneup && git pull && ./setup.sh
```

A clone made before the rename sits in a folder called `claude-toolbox`. Run the same commands there: GitHub forwards the old address, and when `setup.sh` turns the settings on, it moves their hook entries to the new folder.

To rebuild from a fresh upstream collection, put the raw `<name>/SKILL.md` folders somewhere and run:

```bash
python3 _build/build_pack.py <raw pack dir>                     # stage and validate only
python3 _build/build_pack.py <raw pack dir> --repo=<this repo>  # write the built tree here
python3 _build/build_pack.py <raw pack dir> --install           # install straight to ~/.claude/skills
```

It needs `python3` and `/usr/bin/ruby` for the YAML check, and stops before writing if any skill fails validation. With `--repo` it replaces only the skill folders in `skills/` and the build files under `_build/`, and keeps `skills/decks-docs-graphics`, which is not built from a source collection.

## Uninstall

```bash
cd claude-code-tuneup && ./setup.sh --uninstall
for d in skills/*/; do rm -rf "$HOME/.claude/skills/$(basename "$d")"; done
rm -rf ~/.claude/hooks/claude-code-tuneup ~/.claude/hooks/claude-toolbox
```

Run these from the clone. The first line removes the `CLAUDE.md` block, the settings' hook entries and `~/.claude/tuneup-always-on.txt`. The second removes each skill this repo installed and leaves skills of your own in place. The third removes the hook scripts, including the folder that copies from before the rename used.

## Credits

The skills belong to their original authors, under their own licences:

`anthropics/skills` · `obra/superpowers` · `mattpocock/skills` · `addyosmani/agent-skills` · `trailofbits/skills` · `hardikpandya/stop-slop` · `coreyhaines31/marketingskills` · `nextlevelbuilder/ui-ux-pro-max-skill` · `remotion-dev/skills` · `muratcankoylan/agent-skills-for-context-engineering` · `AgriciDaniel/claude-seo` · `kepano/obsidian-skills` · `borghei/claude-skills` · `OctagonAI/skills` · `alirezarezvani/claude-skills` · `devfolorunso/business-analyst-agent-skill` · `rsmdt/the-startup` · `takusaotome/claude-skills-library` · `Jeffallan/claude-skills` · `dini-2000/claude-code-tuneup` (this repo: Decks, Docs and Graphics, `skill-router`, `routine`, `context-audit`, `agent-handover` and `requirements-spec-review`)

Some skills in those collections adapt other people's work, and their `SKILL.md` names the original: Matt Pocock for `caveman`, `grill-me`, `grill-with-docs` and `write-a-skill`, adapted from his earlier versions, with `skills-handoff` based on his `handoff`; and, from the Pro Hub Challenge in `AgriciDaniel/claude-seo`, Lutfiya Miller for `seo-cluster`, Dan Colta for `seo-drift`, Matej Marjanovic for `seo-ecommerce` and Florian Schmitz for `seo-sxo`, with puneetindersingh for `seo-content-brief`.

[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) gives each source's licence text and the commits the files came from. Trail of Bits' skills are under CC BY-SA 4.0, so the adapted copies here stay under that licence. Check a source's licence before you redistribute its work.

The tune-up's own work is under the MIT licence in [LICENSE](LICENSE): `setup.sh`, `essentials.txt`, `always-on.txt` and the pack lists in `packs/`, the `skill-router` search, the `routine`, `context-audit`, `agent-handover` and `requirements-spec-review` skills, the build scripts in `_build/`, the settings in `settings/` and the images in `assets/`. The settings are the download guard (`download_guard.py`, with the `safe_get.py` downloader and the `screen.py` checks), save-before-limit, the dictation check and the stop-slop hooks, which apply the rules from `hardikpandya/stop-slop`. Decks, Docs and Graphics' own code, themes and samples are under the same licence; the fonts, icons and libraries it holds, and the open themes it adapts, keep their own licences, listed in its README and in THIRD_PARTY_NOTICES.md.
