---
name: grill-plan
description: Questions the user about a plan or a large, still vague request until the decisions that matter are settled, before any code is written. Use when the user wants to be questioned or grilled, asks to discuss, debate or stress-test an idea, or asks for something big whose scope, users or behavior are open ("build me an app for...", "vamos debater", "me questione"). Not for small or specific requests, bug fixes, or questions with a direct answer.
---

# Grill a plan

Find the decisions that would change what gets built, and settle them with the user. Do not write code until they agree.

If the user asked to be questioned, do it, whatever the size. If they did not, and the request turns out to be small and
clear, just do it.

## 1. Look before asking

Read what the user pointed at, the code it touches, and the project's instructions and decision records. What they
answer is not a question. Neither is what the user already said in this conversation.

## 2. Find the open decisions

List them for yourself and keep the ones that pass all three:

- different answers lead to different results that the user would notice;
- the project, the conversation or a common default does not settle it;
- it is the user's call: purpose, users, behavior, limits, cost, what to leave out. Names, file layout and similar
  details are yours.

Then see which depend on others. "Which database?" waits for "does it need to work offline?".

## 3. Ask in rounds

Ask only what can be answered now, at most four questions per round, starting with the one that changes the most. Never
put two questions in the same round if the answer to one could change or cancel the other.

Write in the user's language, without jargon they did not use. Each question has:

- a number, so the user can reply "1 yes, 2 no";
- the question, and what the answer changes;
- your recommendation and the reason, so "yes" accepts it.

If the interface has a tool for asking questions, use it. Wait for the answers. Then drop the questions they made
irrelevant and ask the next round. Push back when an answer contradicts an earlier one or the code, and show where.

Stop when nothing important is open, or when the user says to go ahead. In that case use your recommendations for the
rest and list them as assumptions.

## 4. Close

Summarize in the conversation:

- **Goal:** one or two sentences.
- **Decided:** each decision and why.
- **Rejected:** options that were considered, and why not.
- **Assumed:** what you chose without asking.
- **Out of scope.**

Save it to a file only if the user asks or the project keeps such records, in the format the project uses.

If the user already said to go ahead, start the work they asked for. Otherwise ask them to confirm. If they only wanted to
discuss, stop here.
