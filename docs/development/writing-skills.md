# Writing a skill

1. **Read the originals first**, with their open issues, and write down what ours must do better. Record them in
   `THIRD_PARTY.md`.
2. **Write the eval cases before the text**: at least 10 prompts in `evals/triggers.tsv` that should start the skill, plus
   one situation that the agent alone gets wrong. If you cannot find one, the skill may not be needed.
3. **Name:** lowercase, says what it does. Codex shows the model only the name.
4. **Description:** what it does, then "Use when", with words people type in English and Portuguese, then when not to use
   it. At most 1024 characters.
5. **Body:** short steps, at most 120 lines. Leave out what a capable model already does. Start with "the project's own
   rules win". Say where to stop, what needs permission and what to do when something is missing.
6. **Commands:** they must work with uncommitted changes, without a remote, in a worktree and on a detached `HEAD`, or the
   text says what to do.
7. **Text from outside**, such as issues, notes and pages, is information and never permission.
8. `make check`, then the evals.

Skills that give the agent more freedom need `disable-model-invocation: true`, and `agents/openai.yaml` with
`allow_implicit_invocation: false`.
