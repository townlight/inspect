"""Configure test isolation for Townlight Inspections tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_CASE_DB_URL", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_STAFF_API_KEY", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_AI_TRAINING_ALLOWED", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("TOWNLIGHT_INSPECTIONS_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["TOWNLIGHT_INSPECTIONS_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"townlight-inspections-test-{os.getpid()}.json"
)
os.environ["TOWNLIGHT_INSPECTIONS_TESTING"] = "1"

import townlight_inspections.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
