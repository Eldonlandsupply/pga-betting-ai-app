"""Tests for run_weekly.py startup logging."""

from __future__ import annotations

import importlib
import logging
from pathlib import Path

import pytest

import run_weekly


@pytest.fixture
def restore_root_logging():
    """Keep configure_logging(..., force=True) from leaking into later tests."""
    root = logging.getLogger()
    original_handlers = root.handlers[:]
    original_level = root.level
    yield
    for handler in root.handlers[:]:
        root.removeHandler(handler)
        if handler not in original_handlers:
            handler.close()
    for handler in original_handlers:
        root.addHandler(handler)
    root.setLevel(original_level)


def test_import_run_weekly_does_not_create_logs(tmp_path, monkeypatch):
    """Importing run_weekly must not create logs/ or open a log file."""
    monkeypatch.chdir(tmp_path)
    assert not (tmp_path / "logs").exists()
    importlib.reload(run_weekly)
    assert not (tmp_path / "logs").exists()
    assert list(tmp_path.iterdir()) == []


def test_configure_logging_creates_missing_logs_dir(
    tmp_path, monkeypatch, restore_root_logging
):
    """Logging setup must succeed in a temp dir with no pre-existing logs/ folder."""
    monkeypatch.chdir(tmp_path)
    logs_dir = tmp_path / "logs"
    assert not logs_dir.exists()

    log_file = run_weekly.configure_logging()
    assert logs_dir.is_dir()
    assert log_file.exists()
    assert log_file.resolve().parent == logs_dir.resolve()
    assert log_file.name.startswith("pipeline_")
    assert log_file.suffix == ".log"

    run_weekly.log.info("startup logging smoke check")
    for handler in logging.getLogger().handlers:
        handler.flush()
    contents = log_file.read_text(encoding="utf-8")
    assert "startup logging smoke check" in contents


def test_configure_logging_accepts_explicit_temp_log_dir(
    tmp_path, restore_root_logging
):
    """configure_logging can initialize under an arbitrary empty directory."""
    log_dir = tmp_path / "fresh-logs"
    assert not log_dir.exists()

    log_file = run_weekly.configure_logging(log_dir)
    assert log_dir.is_dir()
    assert Path(log_file).is_file()
    assert Path(log_file).parent == log_dir
