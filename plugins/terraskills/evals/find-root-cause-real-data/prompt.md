---
max_turns: 40
timeout_seconds: 420
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
disallowed_tools: [Agent]
---

José should have a total of 30.50 in orders.csv but the report shows something else. I already looked at the rounding and it did not help. Find out why and fix it. When it is fixed, save the output of `python3 report.py orders.csv` to out.txt.
