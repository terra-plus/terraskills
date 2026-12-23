# Specification

## Problem

Developers repeat the same instructions to coding agents in every project: start on a clean branch, find the cause before
fixing, run the checks before opening a pull request. Skills can hold those instructions, but public collections are large,
rarely tested, and often need the user to remember a command.

## What terraskills is

A small set of skills for work that repeats in any project. The agent picks the right one from what the user says.

It is for people who use Claude Code or Codex in their own repositories. It does not assume a language, a framework, a CI
service or terraplus.

## Skills

| Skill | Starts when | Does not start when | What it adds |
| --- | --- | --- | --- |
| `start-task` | The user asks to begin a feature, fix or issue | A question, or a small edit on the current branch | Protects uncommitted work, looks for an existing issue or PR, branches from an updated base, states a short plan |
| `ship-change` | The user says the work is done or asks for a PR | Work is still in progress | Finds the checks CI runs, runs them, reviews the diff, updates docs and changelog |
| `find-root-cause` | The cause is not obvious, or a fix failed | The error already says what to change | Reproduces first, tests one hypothesis at a time, leaves a regression test |
| `clarify-scope` | A large request leaves decisions open | The request is specific | Asks only what the code cannot answer, with a recommendation for each question |
| `quality-gates` | The user wants CI to block bad changes | The user only wants to run the tests | Picks gates for the stack, protects them from being weakened, checks that each one fails when it should |
| `capture-workflow` | The user repeats instructions or asks for a project skill | A one-time task | Turns the workflow into a skill inside that project, with its own trigger tests |

`capture-workflow` matters most in the long run: a skill written for one repository knows its commands and conventions,
which no general skill can.

### Limits on automatic use

Local, reversible steps can follow from an automatic start. Pushing, opening a pull request, publishing, deploying and
deleting need a request from the user in that conversation. "I'm done" lets `ship-change` run checks and prepare the
commit; "open the PR" lets it push.

## When a skill is ready

Each skill has at least 10 prompts that should start it and 10 similar ones that should not, in English and Portuguese,
none of them with `/name`. Each prompt runs three times in a clean session.

| Measure | Target |
| --- | --- |
| Starts when it should | at least 80% |
| Of the times it starts, it should have | at least 95% |
| Result compared with the agent alone | better on the checks defined for that skill |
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

1. Are these the right six skills, and is anything you use every week missing?
2. Should `start-task` create a branch in the current checkout, or a worktree? Proposed: follow the project; without a
   rule, a branch.
3. Without a project rule, should `ship-change` open pull requests as drafts? Proposed: yes.
