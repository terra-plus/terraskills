# 0003: Write our own, adapt rarely

Date: 2026-12-23. Status: proposed.

## Context

Good skills already exist elsewhere. Copying them brings licenses, updates and security review. The owner also keeps
[AgentPicks](https://github.com/nadezhdkov/agentpicks), a catalog that links to other people's skills.

## Decision

- terraskills publishes skills that we write, test and maintain. AgentPicks lists the ones from other people.
- A skill can be adapted only from a source under MIT, Apache-2.0, BSD or CC0, when we need a real change to it. The source,
  commit and license notice stay with it.
- Every script in an adapted skill is read before it enters the repository.

## Consequences

- The set grows slowly.
- Popular skills from skills.rest or elsewhere are references here, not content.
