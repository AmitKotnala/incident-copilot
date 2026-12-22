# Contributing

## Workflow
1. Branch per module task: `feat/m6-sql-guard`, `fix/m2-reconnect`, `chore/m0-ci`.
2. TDD: write the failing test, watch it fail, implement, watch it pass.
3. Commit with [Conventional Commits](https://www.conventionalcommits.org/): `feat(agent): …`, `fix(ingest): …`.
4. Open a PR into `main`. CI must be green. Review, then **squash-merge**.
5. Releases are tagged `vX.Y.Z` (or `warehouse-mcp-vX.Y.Z`) with a repo-level `CHANGELOG.md` entry.

## Module rules (enforced)
Every module (`packages/*`, `pipeline/*`, `ui/`, `infra/*`) has:
- `README.md` from `docs/templates/MODULE_README.md`, with sections in this order: Purpose ·
  Responsibilities & non-goals · Public interface · Configuration · Run & test · Design decisions ·
  Known limitations · Interview notes.
- `CHANGELOG.md` from `docs/templates/CHANGELOG.md`. Changes to `src/`, `models/`, `app/` (or anything
  in `infra/*`) without a CHANGELOG entry **fail CI** (`scripts/check_changelog.py`).

Also:
- Interface change → update the README "Public interface".
- Cross-module decision → ADR in `docs/adr/` (MADR).
- Config only from env via pydantic-settings; list every variable in `.env.example`.
- Logging via structlog JSON; no `print` in `src/` (ruff `T20` enforces it).
- mypy strict and ≥ 80% coverage per Python package.

## Local setup
```bash
make setup   # uv installs Python, all packages, dev tools, git hooks
make check   # lint + typecheck + tests
```
