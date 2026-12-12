"""Tests for the `datalens demo` command."""

import importlib.util
import subprocess

from click.testing import CliRunner

from datalens_ai.cli import main


def test_demo_explains_missing_streamlit(monkeypatch):
    real_find_spec = importlib.util.find_spec

    def find_spec(name, *args, **kwargs):
        if name == "streamlit":
            return None
        return real_find_spec(name, *args, **kwargs)

    monkeypatch.setattr(importlib.util, "find_spec", find_spec)
    result = CliRunner().invoke(main, ["demo"])
    assert result.exit_code == 1
    assert "Streamlit is not installed" in result.output


def test_demo_passes_on_the_streamlit_exit_code(monkeypatch):
    calls = []

    def fake_run(cmd, *args, **kwargs):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 3)

    real_find_spec = importlib.util.find_spec

    def find_spec(name, *args, **kwargs):
        if name == "streamlit":
            return object()
        return real_find_spec(name, *args, **kwargs)

    monkeypatch.setattr(importlib.util, "find_spec", find_spec)
    monkeypatch.setattr(subprocess, "run", fake_run)
    result = CliRunner().invoke(main, ["demo"])
    assert result.exit_code == 3
    assert calls and calls[0][1:4] == ["-m", "streamlit", "run"]
    assert calls[0][4].endswith("streamlit_app.py")
