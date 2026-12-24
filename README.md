# terraskills

The most useful skills for coding agents, rewritten, tested and kept in one place. They work in any project, whatever its
language or stack, and your agent uses them on its own when the task calls for one.

> **Status:** first seven skills, not released yet. See the [roadmap](ROADMAP.md) and the
> [test results so far](docs/development/evals.md).

In Claude Code:

```
/plugin marketplace add terra-plus/terraskills
/plugin install terraskills@terra-plus
```

- **Built on what people use.** We start from the most installed skills and from how engineering teams work, fix the
  problems their users report, and credit the authors.
- **Tested.** A skill is published only if it starts when it should and does better than the agent alone.
- **Your project comes first.** If the repository has its own rules or its own skill for the job, those win.
- **No surprises.** A skill that starts on its own never pushes, publishes, deploys or deletes unless you asked for it.
- **Claude Code and Codex.** Plain `SKILL.md` files, in the open [Agent Skills](https://agentskills.io/specification) format.

## Planned skills

| Job | Skills |
| --- | --- |
| Decide | `grill-plan`, `plan-roadmap`, `write-issue` |
| Build | `start-task`, `find-root-cause`, `test-first`, `design-interface` |
| Check | `review-change`, `security-pass`, `quality-gates` |
| Deliver | `ship-change`, `release-version`, `handoff` |
| Hand over the whole job | `autonomy`, which only you can start |
| Improve your setup | `setup-terraskills`, `capture-workflow` |

What each one does, and which come first: [specification](docs/product/spec.md#skills).

Skills that need [terraplus](https://github.com/terra-plus/terraplus) will live in a separate, optional plugin.

## Documentation

| Topic | Where |
| --- | --- |
| What it does and how skills are chosen | [docs/product/spec.md](docs/product/spec.md) |
| Decisions | [docs/decisions/](docs/decisions/) |
| Which skills people use, and their problems | [docs/research/skills-in-use.md](docs/research/skills-in-use.md) |
| Instructions for AI agents | [AGENTS.md](AGENTS.md) |

## License

[Apache License 2.0](LICENSE)
