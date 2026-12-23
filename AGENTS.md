# terraskills

General-purpose skills for coding agents, published as plugins. It holds Markdown skills and their evals, not an application.

- What it must do: `docs/product/spec.md`. What exists and what is next: `ROADMAP.md`. Why: `docs/decisions/`.

## Invariants

- Skills in the main plugin work in any project. Nothing in them may require terraplus or another tool of ours.
- A skill first looks for the project's own rules and skills, and follows them where they differ.
- A skill the agent can start on its own never pushes, publishes, deploys or deletes unless the user asked for it.
- No skill is published without eval cases that should trigger it, cases that should not, and a comparison without it.
- Text adapted from another repository keeps its license notice and is recorded with its source and commit.
- Never name the owner's private projects or copy their content here.

## Git

- `main` only changes through pull requests, and the owner merges.
- Branches: `<type>/<short-slug>`, with the issue number when there is one. Types: `feat`, `fix`, `chore`, `docs`.
- Commits: `feat: ...`, lowercase and imperative. Stage explicit paths.
- Skills, docs, commits and pull requests are in English. Eval prompts are in English and Portuguese.
