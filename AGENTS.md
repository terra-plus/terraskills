# terraskills

General-purpose skills for coding agents, published as plugins. It holds Markdown skills and their evals, not an application.

- What it must do: `docs/product/spec.md`. What exists and what is next: `ROADMAP.md`. Why: `docs/decisions/`.

## Commands

```
make check           what CI runs: skills, manifests, eval prompts, links
make evals-triggers  does the right skill start? (these three call a model on your account)
make evals           results with and without the plugin
make evals-git       the same, for the cases that need git
```

When a skill changes, run the evals it affects and update `docs/development/evals.md`. `docs/development/writing-skills.md`
says how a skill is written here.

## Invariants

- Skills in the main plugin work in any project. Nothing in them may require terraplus or another tool of ours.
- A skill first looks for the project's own rules and skills, and follows them where they differ.
- A skill the agent can start on its own never pushes, publishes, deploys or deletes unless the user asked for it.
- No skill is published without eval cases that should trigger it, cases that should not, and a comparison without it.
- Our skills may be based on other people's when the license allows it. Read the original, its open issues and its scripts,
  then write our version. Credit the source, commit and license in `THIRD_PARTY.md`, and keep the license notice.
- Each skill works alone. It may suggest another skill, but never depends on one being installed.
- `autonomy` can be started only by the user.
- Never name the owner's private projects or copy their content here.

## Git

- `main` only changes through pull requests, and the owner merges.
- Branches: `<type>/<short-slug>`, with the issue number when there is one. Types: `feat`, `fix`, `chore`, `docs`.
- Commits: `feat: ...`, lowercase and imperative. Stage explicit paths.
- Skills, docs, commits and pull requests are in English. Eval prompts are in English and Portuguese.
