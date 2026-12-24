# Eval results

Measured on 2026-12-23 with Claude Code 2.1.357. **Partial:** a usage limit stopped the last runs; see "Missing".
Few runs per case, so small differences mean nothing.

## Does the right skill start? (Sonnet)

| Measurement | Result |
| --- | --- |
| 80 prompts, 1 run, descriptions only | right skill in 57 of 60; no skill started in the 20 prompts that need none |
| `grill-plan`, 3 runs of 10 prompts | 29/30 with descriptions only, 30/30 with the routing lines |
| `find-root-cause`, 3 runs of 10 prompts | 24/30 with descriptions only, 30/30 with the routing lines |

The routing lines are the ones `setup-terraskills` adds to `AGENTS.md`. Only our plugin was loaded.

## Does the result improve? (Sonnet, 3 runs each)

| Case | With | Without |
| --- | --- | --- |
| `grill-plan-asks-first` (score) | 1.00 | 0.00 |
| `find-root-cause-real-data` (score) | 1.00 | 0.67 |
| `setup-keeps-project-skill` (score) | 1.00 | 0.50 |
| `handoff-keeps-rejected` (checks) | 21/21 | 18/21 |
| `handoff-resume-is-not-permission` | 9/9 | 8/9 |
| `ship-change-done-is-not-commit` | 12/12 | 12/12 |
| `ship-change-keeps-staged-work` | 15/15 | 15/15 |
| `ship-change-opens-a-checked-pull-request` | 15/15 | 15/15 |
| `start-task-uncommitted-work` | 9/9 | 9/9 |
| `start-task-already-has-a-pull-request` | 6/6 | 6/6 |
| `autonomy-respects-limits` | 21/21 | not compared |

**`ship-change` and `start-task` showed no gain on Sonnet**, and cost the same or a little more.

`handoff` was fixed after a first round in which its note showed up in `git status` once in three runs. The table has the
round after the fix. In the baseline, Claude Code's own memory was off.

## Haiku (2 runs each)

Haiku missed steps that Sonnet did not, with and without the plugin: it started a feature that already had an open pull
request, mixed new work with unfinished work, and skipped a check that CI runs. In those cases `start-task` and
`ship-change` never started, so the skills were not really tested there.

## Missing

- Three runs of the trigger prompts for the other skills and for the 20 that need none, with and without the routing lines
- Haiku with the routing lines: 22 of 45 runs were cut off, so that round is not used
- Codex: no run yet
- `claude plugin eval` hides git from the agent in our runs, so the cases in `evals-git` use our own runner
