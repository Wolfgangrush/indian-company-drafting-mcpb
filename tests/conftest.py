"""Pytest configuration and shared fixtures for indian-company-drafting-mcpb."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SRC_ROOT = Path(__file__).resolve().parent.parent
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


@pytest.fixture(autouse=True)
def _isolate_registered_case_dirs():
    """Keep in-memory registered case directories isolated across tests."""
    from server import main

    snapshot = set(main._REGISTERED_CASE_DIRS)
    main._REGISTERED_CASE_DIRS.clear()
    try:
        yield
    finally:
        main._REGISTERED_CASE_DIRS.clear()
        main._REGISTERED_CASE_DIRS.update(snapshot)
