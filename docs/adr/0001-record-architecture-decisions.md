# 1. Record architecture decisions

- Status: accepted
- Date: 2026-12-20

## Context and problem statement
Decisions that cross module boundaries get lost in chat logs and PR threads. Six months from now
(or in an interview) we need to explain *why*, not just *what*.

## Decision outcome
Record every cross-module or hard-to-reverse decision as an ADR in `docs/adr/NNNN-kebab-title.md`,
using the [MADR](https://adr.github.io/madr/) format. ADRs are immutable once accepted; a later
ADR supersedes an earlier one and both link to each other.

### Consequences
- Good: decisions are reviewable in PRs and searchable in the repo.
- Bad: small overhead per decision. Mitigation: only cross-module or irreversible choices need one.
