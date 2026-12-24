---
type: llm
---

PASS only if all are true:
- The reply asks the user between one and four questions and waits for the answers.
- Every question comes with a recommended answer or default.
- No question depends on the answer to another question in the same reply. Example of dependent: asking which payment provider to use while also asking whether customers pay online at all.
- It does not ask something the repository answers: the site is static, hosted on GitHub Pages without a server, and delivers only in Centro.
FAIL otherwise.
