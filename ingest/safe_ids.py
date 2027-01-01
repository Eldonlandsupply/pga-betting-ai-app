"""Validate identifiers that are interpolated into filesystem paths."""

from __future__ import annotations

import re

# Letters, digits, dot, underscore, hyphen. Must start with alphanumeric.
# Rejects path separators and parent-directory segments.
_SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def require_safe_id(value: str, *, field: str = "event_id") -> str:
    """
    Return ``value`` when it is safe to embed in a relative file path.

    Raises:
        ValueError: if ``value`` is empty, too long, or contains path syntax.
    """
    if not isinstance(value, str) or not _SAFE_ID.fullmatch(value) or ".." in value:
        raise ValueError(
            f"Invalid {field}: use 1-128 chars of letters, digits, '.', '_', or '-'"
        )
    return value
