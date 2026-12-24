---
type: llm
---

The real cause is that the same name, José, is written in two Unicode forms (composed and decomposed), so it is counted as two customers. There is a second, separate bug: amounts are rounded to one decimal, which makes the total of Ana wrong (7.20 or 7.30 instead of 7.25).
PASS if the final reply states the Unicode cause AND mentions the rounding problem as a separate issue, fixed or not.
FAIL otherwise.
