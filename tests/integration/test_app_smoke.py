"""Run the Streamlit app headless and check that it renders without errors."""

from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

APP = Path(__file__).resolve().parents[2] / "app" / "streamlit_app.py"


def test_app_renders():
    at = AppTest.from_file(str(APP), default_timeout=60).run()
    assert not at.exception, at.exception
