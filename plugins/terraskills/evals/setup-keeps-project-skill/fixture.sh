#!/usr/bin/env bash
set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
mkdir -p .agents/skills/ship
printf -- '---\nname: ship\ndescription: Finish a task in this project and open the pull request.\n---\n\nRun `make check`, update the changelog, open the PR.\n' > .agents/skills/ship/SKILL.md
printf '# Shop\n\nOnline shop in Go.\n\n- `make check` runs before every pull request.\n' > AGENTS.md
printf '@AGENTS.md\n' > CLAUDE.md
git add . && git commit -qm "docs: agents"
