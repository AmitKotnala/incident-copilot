# Changelog

Repo-level release notes. Module detail lives in each module's own `CHANGELOG.md`.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning: [SemVer](https://semver.org/).

## [Unreleased]

### Added
- 2026-12-20: M0 repo foundation: uv workspace (Python 3.15), module scaffold with README/CHANGELOG
  per module, ADRs 0001–0002, CI (lint, mypy, tests, changelog guard, gitleaks), pre-commit.
- 2026-12-30: changelog guard logic in `scripts/check_changelog.py`, with tests.

### Fixed
- 2026-12-30: Point `.pre-commit-config.yaml` at vendored JSON schemas so the editor can validate
  the file without fetching SchemaStore (avoids `EAI_AGAIN` when that host's DNS fails).
