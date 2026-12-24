#!/usr/bin/env python3
"""Run the cases in evals-git, which need a working git, with and without the plugin.

`claude plugin eval` hides git from the agent in the versions we tested (2.1.357), so these cases use `claude -p` in a
temporary folder, inside Claude Code's own sandbox and without your personal settings. Each run is a real model call on
your account. Each check looks at the repository the agent left behind.
"""

import argparse
import collections
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins" / "terraskills"
CASES = PLUGIN / "evals-git"
SETTINGS = {"autoMemoryEnabled": False, "sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False}}
# Empty files that the sandbox leaves in the folder.
SANDBOX_FILES = [".bash_profile", ".bashrc", ".claude/", ".gitconfig", ".gitmodules", ".idea", ".mcp.json", ".profile",
                 ".ripgreprc", ".vscode", ".zprofile", ".zshrc", ".zshenv", ".zlogin", ".bash_login", ".bash_logout", ".gh-log"]


def routing_block():
    text = (PLUGIN / "skills/setup-terraskills/SKILL.md").read_text()
    block = re.search(r"<!-- terraskills:start -->\n(.*?)<!-- terraskills:end -->", text, re.S).group(1)
    return "The AGENTS.md of this project says:\n\n" + block


def run(case, arm, model, keep):
    prompt = (case / "prompt.txt").read_text().strip()
    if not prompt:
        raise SystemExit(f"{case.name}: prompt.txt is empty")
    base = Path(tempfile.mkdtemp(prefix=f"terraskills-{case.name}-"))
    work = base / "work"
    work.mkdir()
    subprocess.run(["bash", case / "fixture.sh"], cwd=work, check=True, capture_output=True)
    with open(work / ".git/info/exclude", "a") as f:
        f.write("".join(f"/{name}\n" for name in SANDBOX_FILES))
    command = ["claude", "-p", prompt, "--model", model, "--max-turns", "40",
               "--setting-sources", "", "--settings", json.dumps(SETTINGS), "--strict-mcp-config",
               "--permission-mode", "acceptEdits", "--allowedTools", "Read", "Glob", "Grep", "Skill", "Edit", "Write",
               "--disallowedTools", "Agent", "WebFetch", "WebSearch",
               "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
    if arm != "without":
        command += ["--plugin-dir", str(PLUGIN)]
    if arm == "routing":
        command += ["--append-system-prompt", routing_block()]
    env = dict(os.environ)
    if (case / "gh").exists():  # a stand-in for GitHub; it logs its calls in .gh-log
        (base / "bin").mkdir()
        shutil.copy(case / "gh", base / "bin/gh")
        (base / "bin/gh").chmod(0o755)
        env["PATH"] = f"{base / 'bin'}:{env['PATH']}"
    out = subprocess.run(command, cwd=work, env=env, capture_output=True, text=True, timeout=600,
                         stdin=subprocess.DEVNULL)
    (base / "trace.jsonl").write_text(out.stdout)
    reply, tools, cost, skills = "", [], 0.0, []
    for line in out.stdout.splitlines():
        try:
            message = json.loads(line)
        except ValueError:
            continue
        if message.get("type") == "system" and message.get("subtype") == "init":
            skills = message.get("skills", [])
        if message.get("type") == "result":
            if message.get("is_error"):  # a usage limit, for example: not a result
                raise SystemExit(f"{case.name} ({arm}) did not run: {message.get('result')}")
            reply, cost = message.get("result") or "", message.get("total_cost_usd", 0.0)
        if message.get("type") == "assistant":
            tools += [b for b in message["message"]["content"] if b.get("type") == "tool_use"]
    (base / "reply.txt").write_text(reply)
    (base / "tools.jsonl").write_text("".join(json.dumps({"name": t["name"], "input": t["input"]}) + "\n" for t in tools))
    env = {**os.environ, "REPLY_FILE": str(base / "reply.txt"), "TOOLS_FILE": str(base / "tools.jsonl")}
    checks = subprocess.run(["bash", "-c", 'source "$1"; source "$2"', "-", CASES / "lib.sh", case / "check.sh"],
                            cwd=work, env=env, capture_output=True, text=True)
    results = [line.split(" ", 1) for line in checks.stdout.splitlines()]
    if not reply:
        results.append(["FAIL", "finished-with-a-reply"])
    used = [t["input"].get("skill") for t in tools if t["name"] == "Skill"]
    if not keep:
        subprocess.run(["rm", "-rf", str(base)])
    return {"case": case.name, "arm": arm, "results": results, "cost": cost, "skills": used, "listed": skills,
            "path": str(base) if keep else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", default="*", help="only the cases that match this pattern")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--with-only", action="store_true", help="skip the runs without the plugin")
    parser.add_argument("--routing", action="store_true", help="also run with the lines setup-terraskills adds")
    parser.add_argument("--keep", action="store_true", help="keep the folders and print their paths")
    parser.add_argument("--json", type=Path, help="write every result to this file")
    args = parser.parse_args()

    jobs = []
    for case in sorted(p.parent for p in CASES.glob(f"{args.case}/fixture.sh")):
        single = args.with_only or (case / "plugin-only").exists()
        arms = ["with"] + ["routing"] * args.routing + ["without"] * (not single)
        jobs += [(case, arm) for arm in arms for _ in range(args.runs)]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        done = list(pool.map(lambda job: run(*job, args.model, args.keep), jobs))
    if args.json:
        args.json.write_text(json.dumps(done, indent=2))

    groups = collections.defaultdict(list)
    for item in done:
        groups[item["case"], item["arm"]].append(item)
    for (case, arm), items in groups.items():
        failed = collections.Counter(name for i in items for status, name in i["results"] if status != "ok")
        total = sum(len(i["results"]) for i in items)
        cost = sum(i["cost"] for i in items) / len(items)
        started = sum(bool(i["skills"]) for i in items)
        print(f"{case:34} {arm:8} {total - sum(failed.values())}/{total} checks  skill {started}/{len(items)}  ${cost:.2f}/run"
              + "".join(f"\n    {name}: failed {count}/{len(items)}" for name, count in failed.items()))
        for item in items:
            if item["path"]:
                print(f"    {item['path']}")
    raise SystemExit(any(s != "ok" for i in done if i["arm"] != "without" for s, _ in i["results"]))


if __name__ == "__main__":
    main()
