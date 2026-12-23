# 0002: Automatic use through descriptions and project instructions

Date: 2026-12-23. Status: proposed.

## Context

Users should not have to type `/name`. Agents show the model a list with the name and description of each skill, and the
model loads the one that fits. That list has a small budget, and descriptions are dropped when it overflows.

Descriptions alone may not be enough. In [Vercel's evals](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)
of a documentation skill, the agent never used it in 56% of the cases, and the result was the same as without it (53%).
With instructions in `AGENTS.md` telling the agent to use it, the result rose to 79%. It is one test, of one kind of skill,
but it is the best evidence we found.

## Decision

1. The name says what the skill does. The description starts with the main use, uses words people really type, and says
   when not to use the skill.
2. `setup-terraskills` offers to add a few lines to the project's `AGENTS.md` or `CLAUDE.md`, such as "Before fixing a
   bug whose cause is unknown, use `find-root-cause`". It shows them first, and they can be removed.
3. Evals compare the plugin with and without those lines, using prompts that never mention a skill.
4. Only if skills are still missed, try an optional `UserPromptSubmit` hook that suggests a skill by name. It would run
   locally and call no model.
5. Skills that give the agent more freedom, such as `autonomy`, are never automatic.

## Consequences

- The lines work in Claude Code and Codex. A hook would only work in the first.
- The model still makes the choice, so it will sometimes be wrong. Results depend on the model and on the other skills
  installed, and eval reports name both.
- Every line in `AGENTS.md` is read in every session, so there is one short line per skill.
