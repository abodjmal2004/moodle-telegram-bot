# Contributing to Moodle Telegram Bot

Thanks for your interest in improving the project! This guide covers how to set
up a development environment, the conventions we follow, and how to get a change
merged.

## Code of Conduct

By participating you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
Please report unacceptable behaviour according to [SECURITY.md](SECURITY.md).

## Getting started

```bash
git clone https://github.com/abodjmal2004/moodle-telegram-bot.git
cd moodle-telegram-bot
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env               # fill in BOT_TOKEN and ENCRYPTION_KEY
```

Run the checks before you push:

```bash
ruff check .
pytest -q
python -m build                    # optional, verifies packaging
```

## Project layout

| Path | Purpose |
| --- | --- |
| `moodle_telegram_bot/app.py` | Builds the `Application`, registers handlers, runs polling |
| `moodle_telegram_bot/config.py` | Environment-based settings and feature flags |
| `moodle_telegram_bot/handlers/` | Telegram command/callback handlers |
| `moodle_telegram_bot/services/` | Moodle scraping, notifications, email, sessions |
| `moodle_telegram_bot/middlewares/` | Rate limiting and other cross-cutting logic |
| `moodle_telegram_bot/database/` | SQLAlchemy models and session bootstrap |
| `moodle_telegram_bot/utils/` | Escaping, rich-text and emoji helpers |
| `tests/` | pytest suite (no network access required) |

## Coding guidelines

- Target Python 3.10+ and keep the code compatible with 3.10, 3.11 and 3.12.
- Follow PEP 8; `ruff check .` must pass.
- Every text coming from Moodle or from a user and rendered with
  `parse_mode="HTML"` must be passed through `moodle_telegram_bot.utils.html_escape.esc`.
- New behaviour needs a test. Tests must not hit the network or a real Moodle
  instance — use SQLite temp files and mocks.
- Keep user-facing strings consistent with the existing Arabic/English style.
- Do not commit secrets, `.env` files, databases or screenshots that contain
  personal data.

## Commit messages

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat(handlers): add /deadlines pagination
fix(config): accept feature flags written as "yes"
docs: document ENCRYPTION_KEY rotation
test(database): cover unique seen-item index
```

## Pull requests

1. Fork the repository and create a branch: `git checkout -b feat/short-name`.
2. Keep each PR focused on one change; small PRs are reviewed faster.
3. Make sure `ruff check .` and `pytest -q` pass locally.
4. Fill in the pull request template and link related issues (`Closes #12`).
5. CI must be green before a maintainer merges.

## Reporting bugs and requesting features

Use the issue templates on GitHub. For bug reports include the Python version,
the exact command you ran, the traceback, and the relevant part of `.env` with
secrets removed.

## Security issues

Please **do not** open a public issue for vulnerabilities — follow
[SECURITY.md](SECURITY.md).
