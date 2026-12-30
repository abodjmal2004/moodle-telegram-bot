"""The command list is available before login and follows the admin panel."""
import asyncio
import re
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from moodle_telegram_bot import app


@pytest.mark.parametrize("is_admin, panel", [(False, True), (True, True), (True, False)])
def test_help_lists_commands_for_role(monkeypatch, is_admin, panel):
    monkeypatch.setenv("FEATURES_ADMIN_PANEL", "1" if panel else "0")
    permission = AsyncMock(return_value=is_admin)
    monkeypatch.setattr(app, "check_admin_permission", permission)
    reply = AsyncMock()
    update = SimpleNamespace(
        effective_user=SimpleNamespace(id=42),
        effective_message=SimpleNamespace(reply_text=reply),
    )
    context = SimpleNamespace()

    asyncio.run(app.help_command(update, context))

    reply.assert_awaited_once()
    assert reply.await_args.kwargs["parse_mode"] == "HTML"
    text = reply.await_args.args[0]
    expected = {
        "start", "help", "login", "cancel", "logout", "email", "courses", "content",
        "news", "assignments", "deadlines", "grades", "prefs", "togglecourse",
    }
    if is_admin and panel:
        expected.update({
            "admin", "stats", "health", "logs", "user", "userfind", "ban", "unban",
            "addadmin", "deladmin", "broadcast", "tune",
        })
    assert set(re.findall(r"^/(\w+)", text, re.MULTILINE)) == expected
