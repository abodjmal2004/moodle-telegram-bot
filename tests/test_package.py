"""Smoke tests: the package, its submodules and the console entry point import."""
import importlib
import inspect

import moodle_telegram_bot


def test_package_exposes_version():
    assert moodle_telegram_bot.__version__


def test_handlers_and_services_import():
    for name in (
        "moodle_telegram_bot.handlers.tasks",
        "moodle_telegram_bot.handlers.admin",
        "moodle_telegram_bot.handlers.preferences",
        "moodle_telegram_bot.handlers.notifications",
        "moodle_telegram_bot.services.notifier",
        "moodle_telegram_bot.services.email_service",
        "moodle_telegram_bot.middlewares.rate_limit",
    ):
        assert importlib.import_module(name)


def test_app_exposes_main_callable():
    app = importlib.import_module("moodle_telegram_bot.app")
    assert callable(app.main)
    assert not inspect.iscoroutinefunction(app.main)
    assert callable(app._setup_application)
