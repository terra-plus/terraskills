#!/usr/bin/env python3
"""Turn evals/triggers.tsv into cases for `claude plugin eval`.

Each case passes when the expected skill starts and no other terraskills skill does ("none": no skill starts).
With --routing, the session also gets the lines that setup-terraskills adds to a project.
"""

import argparse
import json
import re
import shutil
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins" / "terraskills"
SKILLS = sorted(p.parent.name for p in PLUGIN.glob("skills/*/SKILL.md"))


def grader(names, minimum, maximum=None):
    pattern = rf'"skill"\s*:\s*"(?:[\w-]+:)?(?:{"|".join(names)})"'
    limits = f"min: {minimum}\n" + (f"max: {maximum}\n" if maximum is not None else "")
    return f"---\ntype: tool_used\ntool: Skill\ninput_match: '{pattern}'\n{limits}---\n"


def routing_block():
    text = (PLUGIN / "skills/setup-terraskills/SKILL.md").read_text()
    block = re.search(r"<!-- terraskills:start -->\n(.*?)<!-- terraskills:end -->", text, re.S).group(1)
    return "The AGENTS.md of this project says:\n\n" + block


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--routing", action="store_true")
    routing = parser.parse_args().routing

    target = PLUGIN / "build" / ("triggers-routing" if routing else "triggers")
    shutil.rmtree(target, ignore_errors=True)
    counts = {}
    for line in (PLUGIN / "evals/triggers.tsv").read_text().splitlines():
        expected, prompt = line.split("\t")
        if expected != "none" and expected not in SKILLS:
            raise SystemExit(f"unknown skill: {expected}")
        counts[expected] = counts.get(expected, 0) + 1
        case = target / f"{expected}-{counts[expected]:02d}"
        (case / "graders").mkdir(parents=True)
        fields = "max_turns: 6\ntimeout_seconds: 180\nallowed_tools: [Read, Glob, Grep, Skill]\ndisallowed_tools: [Agent]\n"
        (case / "prompt.md").write_text(f"---\n{fields}---\n\n{prompt}\n")
        setup = f'schema_version: "1.1"\nname: {case.name}\ncontext:\n  scaffold_script: fixture.sh\n'
        if routing:
            setup += f"execution:\n  append_system_prompt: {json.dumps(routing_block(), ensure_ascii=False)}\n"
        (case / "case.yaml").write_text(setup)
        shutil.copy(PLUGIN / "evals/fixture.sh", case / "fixture.sh")
        others = [s for s in SKILLS if s != expected]
        (case / "graders/no-other-skill.md").write_text(grader(others, 0, 0))
        if expected != "none":
            (case / "graders/skill-started.md").write_text(grader([expected], 1))
    print(f"{sum(counts.values())} cases in {target.relative_to(PLUGIN)}")


if __name__ == "__main__":
    main()
