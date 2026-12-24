---
name: setup-terraskills
description: Adds a few lines to a project's AGENTS.md or CLAUDE.md that tell the agent when to use each terraskills skill, or updates or removes them. Use when the user asks to set up, configure, update or remove terraskills in a project, or says these skills are not being used on their own.
---

# Set up terraskills in a project

Agents often miss a skill that would help. A short table in the project's instructions makes them use it.

## 1. Look

- Read `AGENTS.md` and `CLAUDE.md` at the root of the project, and see whether one imports or links to the other.
- List the project's own skills, in `.agents/skills/` and `.claude/skills/`, and any workflow its instructions describe.
- Check which terraskills skills are available to you in this session.

## 2. Choose the file

- If a `<!-- terraskills:start -->` block exists, use the file that has it.
- If one of the two files imports or links to the other, use the one that has the content.
- If only one exists, use it. If both exist with separate content, ask which one.
- If there is none, propose `AGENTS.md`, plus a `CLAUDE.md` with only `@AGENTS.md` if the user works with Claude Code.

## 3. Propose the block

```markdown
<!-- terraskills:start -->
## Skills

Before work of these kinds, load the skill and follow it.

| When | Skill |
| --- | --- |
| The user asks to be questioned, or a large request has open decisions | `grill-plan` |
| Starting a feature, fix or issue | `start-task` |
| A failure whose cause is not clear, or a fix that did not work | `find-root-cause` |
| The user says the work is done, or asks for a commit, push or pull request | `ship-change` |
| Stopping with unfinished work, or resuming it | `handoff` |

The rules of this project win over a skill, and a skill does not give permission to publish or delete. Only the user starts
`autonomy`.
<!-- terraskills:end -->
```

Change it to fit the project:

- if the project has its own skill or workflow for a row, put that one in the row, or drop the row;
- drop the rows of skills that are not available;
- write it in the language of the file.

Show the exact change and the file, and ask before writing, unless the user already said to apply it without asking.

## 4. Write

Replace what is between the two markers, or add the block at the end if there is none. Leave the rest of the file as it
is, and do not commit.

To remove it, delete the markers and what is between them, and nothing else.

Tell the user it takes effect in the next session, and that everyone who uses the project needs the plugin installed.
