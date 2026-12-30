"""Tests for the changelog guard's decision logic."""

import pytest

from scripts.check_changelog import changed_modules_missing_changelog

ROOTS = ["packages/agent", "packages/api", "pipeline/dbt", "infra/aws", "ui"]


@pytest.mark.parametrize(
    ("changed_files", "expected"),
    [
        pytest.param(["packages/agent/src/agent/graph.py"], ["packages/agent"], id="src"),
        pytest.param(["pipeline/dbt/models/orders.sql"], ["pipeline/dbt"], id="dbt-models"),
        pytest.param(["ui/app/page.tsx"], ["ui"], id="ui-app"),
        pytest.param(["infra/aws/main.tf"], ["infra/aws"], id="infra-any-file"),
        pytest.param(
            ["packages/agent/src/agent/graph.py", "packages/agent/CHANGELOG.md"],
            [],
            id="changelog-updated",
        ),
        pytest.param(["packages/agent/tests/test_x.py"], [], id="tests-only"),
        pytest.param(["README.md"], [], id="root-docs-only"),
        pytest.param([], [], id="no-changes"),
        pytest.param(["packages/agent_v2/src/x.py"], [], id="similar-name-is-not-a-match"),
        pytest.param(
            ["packages/api/src/api/main.py", "packages/agent/CHANGELOG.md"],
            ["packages/api"],
            id="another-modules-changelog-does-not-count",
        ),
        pytest.param(
            ["ui/app/page.tsx", "packages/api/src/api/a.py", "packages/api/src/api/b.py"],
            ["packages/api", "ui"],
            id="sorted-without-duplicates",
        ),
    ],
)
def test_changed_modules_missing_changelog(changed_files: list[str], expected: list[str]) -> None:
    assert changed_modules_missing_changelog(changed_files, ROOTS) == expected
