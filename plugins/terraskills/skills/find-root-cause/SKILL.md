---
name: find-root-cause
description: Finds and proves the cause of a bug before changing code, by reproducing it, testing one theory at a time and leaving a regression test. Use when something is broken, failing, flaky or slow and the cause is not obvious, when an earlier fix did not work, or when the user asks to debug or investigate ("why does this happen?", "it still fails", "descobre o que está causando"). Not for errors that already say what to change, such as a typo or a missing import.
---

# Find the root cause

If the error message already points to the mistake, say so, fix it if the user wants it fixed, run the check that failed,
and stop. This process is for the rest. If the project has its own debugging rules or skill, they win.

If the user asked only why it happens, do not change their files: work in a copy or a separate worktree.

Do not write secrets, tokens or personal data in what you show. Replace them with `<REDACTED>`.

## 1. Make it fail

Get one command that shows the user's symptom, and run it. In order of preference: an existing test, a new test, a script or
request against a local copy of the program, the same input in two versions.

**First check what the command writes, sends or charges.** Never repeat something that reaches real people, money or
production data. Use a copy of the data and local or fake services. If that is not possible, work from the existing
evidence and say what you could not prove.

- It fails for the symptom the user described. A different failure nearby is a different bug.
- Use the user's real input, data and configuration when you have them. Input you made up can prove a different bug.
- For an intermittent failure, run it a fixed number of times and note the rate, such as 7 in 50.
- Make it small and fast, one cut at a time, checking that it still fails.

If you cannot reproduce it, do not guess. Say what you tried and what you need: a log, the input, the version, access.

## 2. Narrow it down

- It worked before: compare the versions. With many commits, use `git bisect start <bad> <good>`, `git bisect run <command>`
  and `git bisect reset` in a separate worktree, so the user's files stay as they are.
- It works elsewhere: compare the two cases and list the differences.
- Wrong value: follow it backwards, from where it shows to where it is first wrong.
- Several parts: check what goes in and out of each one, to find which one breaks.
- Slow: measure with a profiler or timer before reading code.

## 3. Prove the cause

Write down the theories that fit the evidence, most likely first. For each one, say what you would see if it were true
and what would rule it out. Then test one at a time and change one thing at a time. Give temporary logs a unique
mark, so you can remove all of them.

You have the cause when all of these are true:

- it explains every symptom, including when the bug does **not** happen;
- turning the cause on and off makes the failure appear and disappear;
- it matches the user's own case, not only your reproduction.

If something does not fit, it is not the cause yet.

## 4. Fix it

If the user asked only for the cause, report it and stop.

1. Turn the reproduction into a regression test, where the project has a place for it, and see it fail.
2. Fix the cause where it starts, with the smallest change. No other improvements in the same change.
3. See the test pass, run the original reproduction again, and then the related tests. For an intermittent failure, use
   the same loop, with enough runs to notice the old rate.
4. Look for the same mistake in similar places. Report them, and fix them only if they are part of the request.
5. Remove temporary logs and scripts.

If a fix does not work, undo it before trying another. After three failed fixes, stop and tell the user what you learned:
the design may be the problem.

## 5. Report

In a few lines: the cause, the evidence, the fix, how you checked it, and what you could not check.
