"""Swap annie.server.desktop_control for a fake in a test."""

import sys

import pytest

import annie.server


def fake_desktop_control(monkeypatch: pytest.MonkeyPatch, fake: object) -> None:
    """Install `fake` as annie.server.desktop_control (None: it can't be imported).

    sys.modules alone isn't enough: once the real module has been imported (it
    imports fine on Windows), `from annie.server import desktop_control` returns
    the package attribute, and the test drives the real desktop."""
    monkeypatch.setitem(sys.modules, "annie.server.desktop_control", fake)
    if fake is None:
        monkeypatch.delattr(annie.server, "desktop_control", raising=False)
    else:
        monkeypatch.setattr(annie.server, "desktop_control", fake, raising=False)
