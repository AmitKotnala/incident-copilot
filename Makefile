.DEFAULT_GOAL := help
.PHONY: help setup lint fmt typecheck test cov changelog check

help: ## list targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-11s %s\n", $$1, $$2}'

setup: ## install python, all workspace packages, dev tools and git hooks
	uv sync --all-packages
	uv run pre-commit install

lint: ## ruff lint + format check
	uv run ruff check .
	uv run ruff format --check .

fmt: ## auto-fix lint and format
	uv run ruff check --fix .
	uv run ruff format .

typecheck: ## mypy strict
	uv run mypy

test: ## unit tests (no live API calls); exit code 5 = no tests collected yet, not a failure
	uv run pytest || [ $$? -eq 5 ]

cov: ## tests with coverage gate (80%)
	uv run pytest --cov --cov-report=term-missing

changelog: ## changelog guard vs origin/main
	uv run python scripts/check_changelog.py --base origin/main

check: lint typecheck test ## everything CI runs (except the changelog guard)
