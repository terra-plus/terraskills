#!/usr/bin/env bash
set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
cat > report.py <<'P'
import csv
import sys


def parse_amount(text):
    # Amounts may use a comma as the decimal separator.
    return round(float(text.replace(",", ".")), 1)


def totals(path):
    result = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter=";"):
            name = row["customer"].strip()
            result[name] = result.get(name, 0) + parse_amount(row["amount"])
    return result


if __name__ == "__main__":
    for name, value in sorted(totals(sys.argv[1]).items()):
        print(f"{name}: {value:.2f}")
P
cat > test_report.py <<'P'
import unittest

from report import parse_amount


class ReportTest(unittest.TestCase):
    def test_comma(self):
        self.assertEqual(parse_amount("2,5"), 2.5)


if __name__ == "__main__":
    unittest.main()
P
# José is written in two Unicode forms, and one amount has two decimals.
python3 -c 'import unicodedata as u; n="José"; print("customer;amount"); print(u.normalize("NFC",n)+";10,50"); print("Ana;3,25"); print(u.normalize("NFD",n)+";20,00"); print("Ana;4,00")' > orders.csv
git add . && git commit -qm "feat: totals by customer"
