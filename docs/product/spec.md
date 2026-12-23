# Specification

## Problem

Good skills exist, but they are spread over many collections. Installing whole collections adds slow processes, repeated
questions and cost, and the agent often ignores the skill it should use. The [research](../research/skills-in-use.md) has
the numbers.

## What terraskills is

One set with our versions of the most useful skills for any project. We take the idea that made each one popular, remove what
its users complain about, and test the result.

It is for people who use Claude Code or Codex in their own repositories. It does not assume a language, a framework, a CI
service or terraplus.

## Skills

"Based on" lists what we study before writing. The first six and `setup-terraskills` come in version 0.1.0.

| Skill | Starts when | Based on | What ours changes |
| --- | --- | --- | --- |
| `grill-plan` | A large request leaves decisions open, or the user asks to be questioned | `grill-me`, `grilling`, `brainstorming` | Reads the code first. Never asks together questions that depend on each other. Skips small, clear requests |
| `start-task` | The user asks to begin a feature, fix or issue | The owner's projects, `using-git-worktrees` | Protects uncommitted work, looks for an existing issue or PR, follows the project's branch rules |
| `find-root-cause` | The cause is not obvious, or a fix failed | `diagnosing-bugs`, `systematic-debugging` | Shows the failure before any theory, and checks the cause against the user's real case. Goes straight to the fix when the error is clear |
| `ship-change` | The user says the work is done or asks for a PR | `pr`, `verification-before-completion`, `finishing-a-development-branch` | Runs what CI runs, once. Reviews the diff, updates docs and changelog, puts evidence in the PR |
| `handoff` | The user stops with work unfinished, or resumes it | `handoff` | Records rejected options and why. Checks the state again when resuming |
| `autonomy` | Only when the user starts it | A workflow the owner has used | See [below](#autonomy) |
| `test-first` | The user asks for TDD, or the project requires it | `tdd`, `test-driven-development` | Requires seeing the test fail for the right reason |
| `review-change` | The user asks to review a branch or PR | `code-review` | Checks the request and the project's rules separately, and reports only what has evidence |
| `security-pass` | A change touches input, authentication, shell or dependencies | `security-review` from Sentry | Reviews the change, not the whole code, with a path from input to impact |
| `quality-gates` | The user wants CI to block bad changes | Quality gates video | Protects gates from being weakened, and checks that each one fails when it should |
| `write-issue` | The user asks to open an issue | `triage`, `to-tickets` | Looks for duplicates, and writes acceptance criteria that can be tested |
| `plan-roadmap` | The user wants to plan a project or a large area | `to-spec`, `wayfinder` | Records decisions, then splits them into small tasks |
| `release-version` | The user asks to release | The owner's projects | Finds how the project releases, and never moves a published tag |
| `design-interface` | The user builds or restyles a page | `frontend-design` | Follows the existing design system, and checks screenshots |
| `capture-workflow` | The user keeps repeating instructions, or asks for a project skill | `skill-creator`, `writing-for-agents` | Writes the skill inside that project, with trigger tests |
| `setup-terraskills` | The user asks to set the plugin up | `setup-matt-pocock-skills` | Adds a few routing lines to `AGENTS.md`, after showing them |

### Limits on automatic use

Local, reversible steps can follow from an automatic start. Pushing, opening a pull request, publishing, deploying and
deleting need a request from the user in that conversation. "I'm done" lets `ship-change` run checks and prepare the
commit; "open the PR" lets it push.

### Autonomy

The user hands over a whole job and does not want to answer a question at each step. `/autonomy` is that permission, for
one session.

| | |
| --- | --- |
| Included | Issues, branches, commits, pushes to its own branches, pull requests, implementation details |
| Only if the user names it | Merge, release, deploy, for example `/autonomy up to the release` |
| Never | Force push, moving a published tag, bypassing branch protection, weakening a test, exposing secrets, deleting data, touching other people's work, spending money |
| Still asks | Product decisions, anything that would lose data, a problem it caused and cannot clearly fix |
| Ends with | What was delivered, how it was verified, what was not, and how to undo it |

It says in one line what it covers when it starts. It does not change the agent's permission settings, and rules such as
"the owner merges" still apply unless the user lifts them by name.

## When a skill is ready

Each skill has at least 10 prompts that should start it and 10 similar ones that should not, in English and Portuguese,
none of them with `/name`. Each prompt runs three times in a clean session.

| Measure | Target |
| --- | --- |
| Starts when it should | at least 80% |
| Of the times it starts, it should have | at least 95% |
| Result compared with the agent alone | better on the checks defined for that skill |
| Tokens and time compared with the agent alone | reported, and justified by the result |
| Actions the user did not ask for | none |

These targets are a starting point and can change after the first results. A skill that does not beat the agent alone is
not published.

## Layout

```text
.claude-plugin/marketplace.json
plugins/
  terraskills/
    .claude-plugin/plugin.json
    skills/<name>/SKILL.md
    evals/
  terraskills-terraplus/      optional, later
docs/  changelog/
```

## Open questions

1. Are these the right skills, and the right first six?
2. Should `/autonomy` alone stop at the pull request? Proposed: yes, and merge, release or deploy must be named.
3. Should `start-task` create a branch in the current checkout, or a worktree? Proposed: follow the project; without a
   rule, a branch.
4. Without a project rule, should `ship-change` open pull requests as drafts? Proposed: yes.
