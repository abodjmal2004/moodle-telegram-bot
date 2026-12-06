# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| 1.x | ✅ |

## Reporting a vulnerability

Please **do not** open a public issue for security problems.

Report them privately through one of these channels:

- GitHub Security Advisories: <https://github.com/abodjmal2004/moodle-telegram-bot/security/advisories/new>
- Telegram: <https://t.me/xw_25aa>

Include:

- A description of the issue and its impact
- Steps to reproduce (proof-of-concept if possible)
- The affected version or commit
- Any suggested fix

You can expect an acknowledgement within 72 hours and a status update within
7 days. Once a fix is released, we will credit you in the release notes unless
you prefer to stay anonymous.

## What matters most in this project

This bot stores Moodle credentials, so the following are treated as
high severity:

- Exposure of `.env`, `BOT_TOKEN`, `ENCRYPTION_KEY` or `SMTP_PASSWORD`
- Weaknesses in credential encryption or session handling
  (`moodle_telegram_bot/services/web_session.py`)
- Authentication/authorisation bypasses in the admin panel
  (`moodle_telegram_bot/handlers/admin.py`)
- HTML/parse-mode injection that can be triggered by Moodle content or user input

## Security best practices for self-hosting

- Never commit `.env`; keep `ENCRYPTION_KEY` secret and back it up — losing it
  makes stored Moodle credentials unrecoverable.
- Rotate `BOT_TOKEN` with @BotFather immediately if it leaks.
- Restrict `ADMIN_IDS` to people you trust.
- Use a Gmail **App Password** (not your account password) for SMTP.
- Keep dependencies up to date: `pip install -U -e ".[dev]"` and watch
  Dependabot alerts.
