# 0002: Automatic use through descriptions first

Date: 2026-12-23. Status: proposed.

## Context

Users should not have to type `/name`. Claude Code already shows the model the name and description of each skill, and the
model loads the one that fits. The list has a budget of about 1% of the context window. When it overflows, descriptions are
dropped, and the name is all that is left. Codex has a similar list and limit.

## Decision

1. Rely on the name and description. The name says what the skill does. The description starts with the main use, uses
   words people really type, and says when not to use the skill.
2. Keep the set small, so descriptions stay in the list.
3. Measure with prompts that never mention the skill.
4. Only if skills are still missed, try a `UserPromptSubmit` hook that suggests a skill by name with narrow rules. It would
   be optional, run locally and call no model.

## Consequences

- The model makes the choice, so it will sometimes be wrong. The evals show how often.
- Results depend on the model and on the other skills installed. Eval reports say which model was used.
- A hook would run on every prompt and only work in Claude Code, so it needs evidence first.
