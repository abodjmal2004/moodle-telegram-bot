"""Shared pytest fixtures.

The package reads its configuration from the environment at import time, so we
provide harmless defaults before anything from ``moodle_telegram_bot`` is
imported.
"""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cryptography.fernet import Fernet  # noqa: E402  (needs sys.path first)

os.environ.setdefault("BOT_TOKEN", "123456:TEST-TOKEN")
os.environ.setdefault("ENCRYPTION_KEY", Fernet.generate_key().decode())
os.environ.setdefault("DATABASE_URL", "sqlite://")


@pytest.fixture()
def sqlite_url(tmp_path):
    """A throw-away SQLite database file for a single test."""
    return f"sqlite:///{tmp_path / 'test.db'}"
