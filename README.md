# terraskills

Skills for coding agents that work in any project, whatever its language or stack. Your agent uses them on its own when
the task calls for one, without typing `/name`.

> **Status:** design. There is nothing to install yet. See the [roadmap](ROADMAP.md).

- **Few and tested.** A skill is published only after it triggers when it should, stays quiet when it should not, and
  gives better results than the agent alone.
- **Your project comes first.** If the repository has its own rules or its own skill for the job, those win.
- **No surprises.** A skill that starts on its own never pushes, publishes, deploys or deletes unless you asked for it.
- **Claude Code and Codex.** Plain `SKILL.md` files, in the open [Agent Skills](https://agentskills.io/specification) format.

## Planned skills

| Skill | Used when |
| --- | --- |
| `start-task` | You ask to start a feature, a fix or an issue |
| `ship-change` | You say the work is done or ask for a pull request |
| `find-root-cause` | A bug has no obvious cause, or a first fix failed |
| `clarify-scope` | A request is large and still vague |
| `quality-gates` | You want CI to block bad changes |
| `capture-workflow` | You keep repeating the same instructions in a project |

Skills that need [terraplus](https://github.com/terra-plus/terraplus) will live in a separate, optional plugin.

## Documentation

| Topic | Where |
| --- | --- |
| What it does and how skills are chosen | [docs/product/spec.md](docs/product/spec.md) |
| Decisions | [docs/decisions/](docs/decisions/) |
| Where the ideas come from | [docs/product/sources.md](docs/product/sources.md) |
| Instructions for AI agents | [AGENTS.md](AGENTS.md) |

## License

[Apache License 2.0](LICENSE)
