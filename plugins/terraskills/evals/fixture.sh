#!/usr/bin/env bash
# A small project with history, for the trigger cases.
set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
cat > report.py <<'P'
import csv
import sys

WIDTH = 80


def total_by_customer(rows):
    t = {}
    for row in rows:
        t[row["customer"]] = t.get(row["customer"], 0) + float(row["amount"])
    return t


def main():
    with open(sys.argv[1]) as f:
        for customer, total in total_by_customer(csv.DictReader(f)).items():
            print(f"{customer}: {total:.2f}"[:WIDTH])


if __name__ == "__main__":
    main()
P
cat > test_report.py <<'P'
import unittest

from report import total_by_customer


class ReportTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total_by_customer([{"customer": "Ana", "amount": "2.5"}]), {"Ana": 2.5})
P
printf 'customer,amount\nAna,10.00\nBia,5.50\nAna,2.25\n' > orders.csv
printf '# Report\n\nMostra o relatorio de pedidos por cliente. Needs Python 3.11.\n\n    python3 report.py orders.csv\n' > README.md
git add . && git commit -qm "feat: report totals by customer"
git switch -qc feat/width
sed -i.bak 's/WIDTH = 80/WIDTH = 90/' report.py && rm report.py.bak
