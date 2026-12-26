"""Tests for speech configuration."""

from annie.core.config import SpeechConfig, AnnieConfig


def test_speech_config_defaults():
    cfg = SpeechConfig()
    assert cfg.backend == "auto"
    assert cfg.model == "base"
    assert cfg.language == ""
    assert cfg.device == "auto"
    assert cfg.compute_type == "float16"


def test_annie_config_has_speech():
    cfg = AnnieConfig()
    assert hasattr(cfg, "speech")
    assert isinstance(cfg.speech, SpeechConfig)
    assert cfg.speech.backend == "auto"


def test_annie_system_has_speech_backend():
    """AnnieSystem has a speech_backend attribute."""
    from annie.system import AnnieSystem

    assert "speech_backend" in AnnieSystem.__dataclass_fields__
