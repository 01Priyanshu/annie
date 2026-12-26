from __future__ import annotations

import pytest

annie_desktop = pytest.importorskip("annie.annie_desktop")


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "en"),
        ("", "en"),
        ("   ", "en"),
        ("pt", "pt"),
        (" PT ", "pt"),
        ("es", "es"),
    ],
)
def test_stt_language(monkeypatch, value, expected):
    if value is None:
        monkeypatch.delenv("ANNIE_STT_LANGUAGE", raising=False)
    else:
        monkeypatch.setenv("ANNIE_STT_LANGUAGE", value)
    assert annie_desktop._stt_language() == expected


def test_system_prompt_without_reply_language(monkeypatch):
    monkeypatch.delenv("ANNIE_REPLY_LANGUAGE", raising=False)
    assert annie_desktop.Brain.system_prompt() == annie_desktop.Brain.SYSTEM


def test_system_prompt_with_reply_language(monkeypatch):
    monkeypatch.setenv("ANNIE_REPLY_LANGUAGE", "Brazilian Portuguese")
    prompt = annie_desktop.Brain.system_prompt()
    assert prompt.startswith(annie_desktop.Brain.SYSTEM)
    expected_suffix = (
        "Always reply in Brazilian Portuguese, whatever language the request is in."
    )
    assert prompt.endswith(expected_suffix)


@pytest.mark.parametrize(
    ("text", "spoken"),
    [
        ("Hello, sir.", True),
        ("Привет, сэр.", True),  # Russian
        ("नमस्ते सर।", True),  # Hindi, Devanagari
        ("42.", True),
        ("...", False),  # punctuation only: nothing to say
        ("___ ", False),
    ],
)
def test_mouth_speaks_sentences_in_any_script(text, spoken):
    mouth = annie_desktop.Mouth.__new__(annie_desktop.Mouth)  # no voice threads
    mouth.q, mouth.gen = annie_desktop.queue.Queue(), 0
    mouth.say(text)
    assert (not mouth.q.empty()) == spoken
