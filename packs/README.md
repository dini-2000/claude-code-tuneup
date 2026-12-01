# Packs

Every skill in this collection sits in one pack, and the packs group into 16 domains. `./setup.sh --pack=<name>` adds a pack to the essentials: a domain's name adds all of its packs, and `<domain>/<pack>` adds one of them. Name several with commas between them. `./setup.sh --list` prints this menu in the terminal.

| Domain | Name | Packs (skills) | Skills |
|---|---|---|---|
| [Writing and documents](writing.md) | `writing` | `prose` (11), `decks` (3), `notes` (10) | 24 |
| [Design and media](design.md) | `design` | `ui` (12), `graphics` (7), `video` (4) | 23 |
| [Marketing and growth](marketing.md) | `marketing` | `strategy` (24), `content` (12), `conversion` (6), `channels` (8), `seo` (25), `ai-search` (3) | 78 |
| [Sales and customers](sales.md) | `sales` | `selling` (13), `customers` (3), `buying` (2) | 18 |
| [Product management](product.md) | `product` | `strategy` (8), `experiments` (4), `specs` (6), `delivery` (9) | 27 |
| [Business analysis](business-analysis.md) | `business-analysis` | `requirements` (4), `process` (3) | 7 |
| [Leadership and strategy](leadership.md) | `leadership` | `advisors` (18), `reviews` (14), `board` (4), `strategy` (23) | 59 |
| [Finance and markets](finance.md) | `finance` | `analysis` (6), `filings` (14), `earnings` (13), `market-data` (33), `trading` (2) | 68 |
| [Compliance, risk and legal](compliance.md) | `compliance` | `security-privacy` (10), `ai` (4), `medical` (13), `legal` (2) | 29 |
| [Research and learning](research.md) | `research` | `desk` (6), `academic` (4), `interviews` (3), `teaching` (2) | 15 |
| [Data and machine learning](data.md) | `data` | `analysis` (3), `engineering` (4), `ml` (2) | 9 |
| [Software engineering](engineering.md) | `engineering` | `architecture` (13), `building` (22), `review` (12), `workflow` (26) | 73 |
| [Testing and QA](testing.md) | `testing` | `browser` (11), `strategy` (4) | 15 |
| [Cloud and DevOps](devops.md) | `devops` | `cloud` (7), `delivery` (4), `reliability` (9) | 20 |
| [Security](security.md) | `security` | `appsec` (19), `code-audit` (25), `fuzzing` (14), `blockchain` (9) | 67 |
| [AI agents and Claude Code](ai.md) | `ai` | `agents` (32), `prompts` (7), `context` (14), `claude-code` (10) | 63 |

## Role packs

A role pack gathers skills from several domains for one job. Each is a text file in this folder with one skill folder per line. To make your own, add a file named with letters, digits, hyphens or underscores, and `setup.sh` takes it by that name.

| Pack | For | Skills |
|---|---|---|
| [`ba`](ba.txt) | Business analysis: requirements, process, backlog and proposal work. | 14 |
| [`technical-ba`](technical-ba.txt) | Technical business analysis: specifications, APIs, data and architecture. | 10 |
