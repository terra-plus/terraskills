#!/usr/bin/env python3
"""Check the skills, manifests, eval prompts and links. This is what CI runs. It makes no model calls."""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "terraskills"
CLAUDE_ONLY = {"argument-hint", "disable-model-invocation"}
PORTABLE = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
problems = []


def check(ok, message):
    if not ok:
        problems.append(message)


def frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    if not match:
        return {}
    return dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)


skills = sorted(PLUGIN.glob("skills/*/SKILL.md"))
check(skills, "no skills found")
for path in skills:
    name, fields = path.parent.name, frontmatter(path)
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64, f"{name}: invalid folder name")
    check(fields.get("name") == name, f"{name}: 'name' must match the folder")
    check(0 < len(fields.get("description", "")) <= 1024, f"{name}: description must have 1 to 1024 characters")
    unknown = set(fields) - PORTABLE - CLAUDE_ONLY
    check(not unknown, f"{name}: unknown fields {sorted(unknown)}")
    check(len(path.read_text().splitlines()) <= 120, f"{name}: longer than 120 lines")
    manual = fields.get("disable-model-invocation") == "true"
    codex = path.parent / "agents/openai.yaml"
    codex_manual = codex.exists() and "allow_implicit_invocation: false" in codex.read_text()
    check(manual == codex_manual, f"{name}: Claude Code and Codex must agree on who can start it")
check(frontmatter(PLUGIN / "skills/autonomy/SKILL.md").get("disable-model-invocation") == "true",
      "autonomy: only the user may start it")

claude = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
codex = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
check(claude["version"] == codex["version"], "the two plugin.json files have different versions")
for entry in market["plugins"]:
    check((ROOT / entry["source"] / ".claude-plugin/plugin.json").exists(), f"marketplace: {entry['source']} not found")
    check("version" not in entry, "marketplace: keep the version only in plugin.json")

automatic = {p.parent.name for p in skills if "disable-model-invocation" not in frontmatter(p)}
prompts = {}
for number, line in enumerate((PLUGIN / "evals/triggers.tsv").read_text().splitlines(), 1):
    parts = line.split("\t")
    check(len(parts) == 2 and (parts[0] in automatic or parts[0] == "none"), f"triggers.tsv:{number}: invalid line")
    check("/" + parts[0] not in line, f"triggers.tsv:{number}: names the skill as a command")
    prompts[parts[0]] = prompts.get(parts[0], 0) + 1
for name in automatic | {"none"}:
    check(prompts.get(name, 0) >= 10, f"triggers.tsv: {name} needs at least 10 prompts")

for path in PLUGIN.glob("evals-git/*/"):
    for name in ("fixture.sh", "prompt.txt", "check.sh"):
        file = path / name
        check(file.exists() and file.read_text().strip(), f"{path.name}: {name} is missing or empty")
for path in [*PLUGIN.glob("evals*/**/*.sh"), *PLUGIN.glob("evals-git/*/gh")]:
    if "build" not in path.parts:
        check(subprocess.run(["bash", "-n", path]).returncode == 0, f"{path.relative_to(ROOT)}: syntax error")

files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], cwd=ROOT, capture_output=True, text=True)
for name in files.stdout.splitlines():
    path = ROOT / name
    if not path.exists():
        continue
    text = path.read_text()
    check(not re.search(r"/home/\w|/Users/\w", text), f"{name}: personal path")
    for link in re.findall(r"\]\(([^)#\s]+)", text):
        check(link.startswith("http") or (path.parent / link).exists(), f"{name}: broken link {link}")

for problem in problems:
    print(f"✗ {problem}")
print(f"{len(problems)} problem(s)" if problems else f"All checks passed: {len(skills)} skills")
sys.exit(bool(problems))
