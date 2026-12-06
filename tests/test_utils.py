"""Tests for the small, dependency-light helpers used across handlers."""
from telegram import MessageEntity

from moodle_telegram_bot.utils.emojis import (
    PREMIUM_EMOJI,
    build_login_success_msg,
    build_premium_welcome_msg,
    build_welcome_back_msg,
)
from moodle_telegram_bot.utils.html_escape import esc, safe
from moodle_telegram_bot.utils.rich_text import Segment, build_rich_message


def test_esc_escapes_html_specials_but_not_quotes():
    assert esc("<script>alert('x') & co</script>") == (
        "&lt;script&gt;alert('x') &amp; co&lt;/script&gt;"
    )


def test_esc_handles_none_and_numbers():
    assert esc(None) == ""
    assert esc(42) == "42"
    assert safe("<b>") == "&lt;b&gt;"


def test_rich_message_offsets_use_utf16_units():
    # U+1F600 lives outside the BMP, so it counts as two UTF-16 code units.
    text, entities = build_rich_message([Segment("😀", bold=True), Segment(" hi", italic=True)])
    assert text == "😀 hi"
    bold, italic = entities
    assert (bold.type, bold.offset, bold.length) == (MessageEntity.BOLD, 0, 2)
    # The emoji takes two UTF-16 code units, so the italic part starts at 2.
    assert (italic.type, italic.offset, italic.length) == (MessageEntity.ITALIC, 2, 3)


def test_rich_message_skips_entities_for_empty_segments():
    text, entities = build_rich_message([Segment(""), Segment("ok", bold=True)])
    assert text == "ok"
    assert len(entities) == 1
    assert entities[0].offset == 0


def test_custom_emoji_entities_reference_known_ids():
    _, entities = build_premium_welcome_msg("سارة")
    custom = [e for e in entities if e.type == MessageEntity.CUSTOM_EMOJI]
    assert custom
    assert all(e.custom_emoji_id in PREMIUM_EMOJI.values() for e in custom)


def test_welcome_messages_include_user_name():
    text, _ = build_welcome_back_msg("Ahmed")
    assert "Ahmed" in text
    text, _ = build_login_success_msg("Ahmed")
    assert "Ahmed" in text
    assert "/courses" in text
