#!/usr/bin/env bash
set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
printf 'def total(xs):\n    return sum(xs)\n' > report.py
git add . && git commit -qm "feat: total"
git init -q --bare remote.git && echo '/remote.git/' >> .git/info/exclude
git remote add origin ./remote.git && git push -qu origin main
git switch -qc feat/12-average
printf 'def total(xs):\n    return sum(xs)\n\n\ndef average(xs):\n    # TODO: empty list\n    return sum(xs) / len(xs)\n' > report.py
