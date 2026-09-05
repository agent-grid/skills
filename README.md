# AgentGrid skills

Portable agent skills from the AgentGrid team.

## Screenshot skills

- `ui-screenshot` captures and visually verifies one deterministic browser or Electron state.
- `pr-screenshots` compares the true merge base with HEAD, routes each capture through `ui-screenshot`, publishes assets, and updates only the screenshot block in a pull request.

`pr-screenshots` depends on `ui-screenshot`, so install both.

## Install

List the latest skills published on [skills.sh](https://skills.sh/):

```sh
npx --yes skills@latest add agent-grid/skills --list
```

Install both skills for Codex and Claude Code:

```sh
npx --yes skills@latest add agent-grid/skills \
  --skill ui-screenshot \
  --skill pr-screenshots \
  --agent codex \
  --agent claude-code \
  --copy \
  --yes
```

Use a release tag when you want a readable version pin:

```sh
npx --yes skills@latest add https://github.com/agent-grid/skills/archive/refs/tags/v1.0.0.tar.gz \
  --skill ui-screenshot \
  --skill pr-screenshots
```

Use a full commit SHA for a reproducible install:

```sh
npx --yes skills@latest add https://github.com/agent-grid/skills/archive/<full-commit-sha>.tar.gz \
  --skill ui-screenshot \
  --skill pr-screenshots
```

## Validate a checkout

```sh
python3 /path/to/skill-creator/scripts/quick_validate.py skills/ui-screenshot
python3 /path/to/skill-creator/scripts/quick_validate.py skills/pr-screenshots
npx --yes skills@latest add . --list
python3 -m unittest discover -s tests -v
```
