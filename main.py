"""Backwards-compatible entry point.

Prefer the installed console script ``moodle-bot`` or ``python -m moodle_telegram_bot``.
"""

from moodle_telegram_bot.app import main

if __name__ == "__main__":
    main()
