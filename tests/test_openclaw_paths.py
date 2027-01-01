"""Tests for OpenClaw packet path validation."""

from __future__ import annotations

from pathlib import Path

from openclaw_integration.pga_tasks import resolve_packet_path


def test_resolve_packet_path_accepts_existing_json(tmp_path: Path) -> None:
    packet = tmp_path / "event.json"
    packet.write_text("{}", encoding="utf-8")
    resolved = resolve_packet_path(str(packet))
    assert resolved == packet.resolve()


def test_resolve_packet_path_rejects_non_json(tmp_path: Path) -> None:
    secret = tmp_path / "notes.txt"
    secret.write_text("nope", encoding="utf-8")
    assert resolve_packet_path(str(secret)) is None


def test_resolve_packet_path_rejects_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "missing.json"
    assert resolve_packet_path(str(missing)) is None
