"""Tests for filesystem identifier validation."""

from __future__ import annotations

import pytest

from ingest.safe_ids import require_safe_id


@pytest.mark.parametrize(
    "value",
    ["players_2026", "event-12", "liv.2026.w3", "A", "masters_2026"],
)
def test_require_safe_id_accepts_plain_identifiers(value: str) -> None:
    assert require_safe_id(value) == value


@pytest.mark.parametrize(
    "value",
    [
        "",
        "../etc/passwd",
        "..",
        "foo/bar",
        "foo\\bar",
        "/abs",
        "foo..bar",
        ".hidden",
        "has space",
        "a" * 129,
    ],
)
def test_require_safe_id_rejects_path_syntax(value: str) -> None:
    with pytest.raises(ValueError, match="Invalid event_id"):
        require_safe_id(value)
