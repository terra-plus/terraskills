# Roadmap

The scope comes from the [specification](docs/product/spec.md).

## Stage 1: design (done)

- [x] Research: most used skills, how teams use them, reported problems
- [x] Specification, first decisions and list of skills agreed

## Stage 2: first six skills

- [x] `grill-plan`, `start-task`, `find-root-cause`, `ship-change`, `handoff`, `autonomy`
- [x] `setup-terraskills`, which adds the routing lines to a project
- [ ] Evals with and without the plugin, and with and without the routing lines ([partial results](docs/development/evals.md))
- [ ] Decide what to do with `start-task` and `ship-change`, which showed no gain on Sonnet
- [x] Marketplace, install instructions, CI validation
- [ ] Install and try the plugin in Codex
- [ ] Tag 0.1.0

## Stage 3: complete the set

- [ ] Writing only the code that is needed: small changes, no unrequested refactors, fewer tokens
- [ ] `test-first`, `review-change`, `security-pass`, `quality-gates`
- [ ] `write-issue`, `plan-roadmap`, `release-version`
- [ ] `design-interface`, `capture-workflow`

## Later

- [ ] Routing hook, only if skills are still missed ([decision 0002](docs/decisions/0002-automatic-use.md))
- [ ] Optional plugin for terraplus

## Out of scope

An installer of our own, skills for one language or framework, and a directory of links to other skills.
