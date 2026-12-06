"""Tests for the environment-driven configuration and feature flags."""
from moodle_telegram_bot.config import Config


def test_default_features_are_enabled():
    assert Config.feature_enabled("courses") is True
    assert Config.feature_enabled("notifications") is True
    assert Config.feature_enabled("admin_panel") is True


def test_unknown_feature_is_disabled():
    assert Config.feature_enabled("does_not_exist") is False


def test_env_can_disable_feature(monkeypatch):
    monkeypatch.setenv("FEATURES_NOTIFICATIONS", "0")
    assert Config.feature_enabled("notifications") is False


def test_env_can_enable_feature(monkeypatch):
    monkeypatch.setenv("FEATURES_EMAIL_NOTIFICATIONS", "yes")
    assert Config.feature_enabled("email_notifications") is True


def test_feature_summary_lists_every_flag():
    summary = Config.feature_summary()
    assert summary.startswith("📋 Feature flags:")
    for name in Config._DEFAULT_FEATURES:
        assert name in summary


def test_validate_reports_missing_token(monkeypatch):
    monkeypatch.setattr(Config, "BOT_TOKEN", "")
    try:
        Config.validate()
    except RuntimeError as exc:
        assert "BOT_TOKEN" in str(exc)
    else:  # pragma: no cover - defensive
        raise AssertionError("validate() should fail without BOT_TOKEN")


def test_email_configured_requires_both_credentials(monkeypatch):
    monkeypatch.setattr(Config, "SMTP_USER", "")
    monkeypatch.setattr(Config, "SMTP_PASSWORD", "")
    assert Config.email_configured() is False
    monkeypatch.setattr(Config, "SMTP_USER", "bot@example.com")
    monkeypatch.setattr(Config, "SMTP_PASSWORD", "secret")
    assert Config.email_configured() is True
