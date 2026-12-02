# Installing with Claude

These steps are for Claude, when someone asks it to install Claude Code Tune-up. Ask before each command and keep each question short. Most people only answer two questions: what work they do, and which settings they want.

1. **Get the files.** Ask where to put them (the home folder is fine), then run `git clone https://github.com/dini-2000/claude-code-tuneup.git` there and `cd claude-code-tuneup`. On Windows, run every command in Git Bash. If git, bash or Python 3 is missing, follow the [Install](README.md#install) steps for the person's computer first. If `~/.claude/skills/skill-router` already exists, this is an update: follow [UPDATE.md](UPDATE.md) instead.
2. **See the menu.** Run `./setup.sh --list`. It prints the role packs, then the 16 domains with their packs and skill counts.
3. **Ask about their work.** One question, such as "What do you mostly use Claude for?", with a few examples: reports and research, marketing, finance, product, sales, engineering, security.
4. **Suggest a basket.** Offer the 13 essentials plus the one to three packs that fit the answer, naming each pack and its skill count from the list. Suggest `developer` to anyone who writes code. A whole domain (`marketing`) suits broad work, and a single pack (`marketing/seo`) suits a narrow job. Some packs also keep one skill always on, such as `copywriting` for `marketing/content` (the list is in [packs/README.md](packs/README.md#always-on-by-pack)). Mention that on-demand skills cost almost no context until a task uses one, so `--all` (596 skills) is fine for people who want everything, and that packs can be added later.
5. **Ask about settings.** `essentials` turns on the stop-slop writing checks and the save-before-limit hook, `all` adds the dictation check and security-guidance warnings, and `none` leaves settings alone.
6. **Install.** Show the command, then run it once the person agrees, with every choice in flags so `setup.sh` asks nothing: `./setup.sh --pack=<names, with commas> --settings=<essentials|all|none>`, or `--essentials` or `--all` in place of `--pack`. A single skill can join with `--skill=<folder name>`.
7. **Finish.** Ask the person to start a new Claude Code session so the always-on block loads. To check the install, run `python3 ~/.claude/skills/skill-router/find.py "<a task they named>"` (`python` on Windows if `python3` is missing).

Later, when `find.py` names a skill that is not installed and the pack that holds it, ask the person before running the `setup.sh` command it prints.
