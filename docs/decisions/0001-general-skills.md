# 0001: General skills, with terraplus support apart

Date: 2026-12-23. Status: accepted.

## Context

The repository belongs to Terra+, whose main project is a Terraform tool. A set of Terraform skills was considered.

## Decision

- terraskills is for any project. The name comes from the organization, not from Terraform.
- Skills that need terraplus go in a separate plugin that people choose to install.
- The repository is public and uses the Apache License 2.0, like terraplus.

## Consequences

- Most users will not have terraplus, so the main plugin never mentions it as a requirement.
- General skills compete with large collections. The difference has to come from testing and from staying small.
