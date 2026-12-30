<p align="center"><img src="assets/banner.png" alt="moodle-telegram-bot" width="100%"></p>

# 🎓 Moodle Telegram Bot - Advanced Academic Assistant

[![CI](https://github.com/abodjmal2004/moodle-telegram-bot/actions/workflows/ci.yml/badge.svg)](https://github.com/abodjmal2004/moodle-telegram-bot/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/moodle-telegram-bot.svg)](https://pypi.org/project/moodle-telegram-bot/)
[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Telegram](https://img.shields.io/badge/Bot-Telegram-blue.svg)](https://core.telegram.org/bots)
[![Framework](https://img.shields.io/badge/Framework-python--telegram--bot-green.svg)](https://python-telegram-bot.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

An advanced, feature-rich Telegram bot designed to integrate seamlessly with **Moodle LMS**. This bot serves as a personal academic assistant, helping students stay updated with their courses, assignments, and grades in real-time.

### 🤖 Live Demo
You can try the bot on Telegram: [@m_alaqsa_bot](https://t.me/m_alaqsa_bot)

---

## 🌟 Key Features

Send `/help` before or after signing in to see the student commands and their arguments.
Admins also see management commands when the admin panel is enabled.

### 👨‍🎓 Student Dashboard
- **Course Overview**: View all enrolled courses with a single tap.
- **Assignments & Deadlines**: Stay on top of your tasks with upcoming deadline reminders.
- **Grades Tracking**: Instant access to your academic performance and grades.
- **Real-time Notifications**: Get notified immediately about new announcements, assignments, or grade updates.
- **Email Integration**: Receive academic updates directly in your inbox.

### 🛠 Admin & Management
- **Advanced Control Panel**: A comprehensive dashboard for bot administrators to monitor and manage the system.
- **Feature Toggles**: Enable or disable specific bot features (Notifications, Email, Admin Panel, etc.) globally without touching the code.
- **System Monitoring**: Track bot statistics, active users, and system health.
- **Security**: Robust encryption for user credentials using `cryptography`.

---

## 📸 Screenshots

<p align="center">
  <img src="assets/screenshots/welcome.png" width="45%" alt="Welcome Screen">
  <img src="assets/screenshots/user_dashboard.png" width="45%" alt="User Dashboard">
</p>
<p align="center">
  <img src="assets/screenshots/admin_panel.png" width="45%" alt="Admin Panel">
  <img src="assets/screenshots/features_control.png" width="45%" alt="Features Control">
</p>

---

## 🚀 Tech Stack

- **Language**: Python 3.10+
- **Bot Framework**: [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) (v20.7)
- **Database**: [SQLAlchemy](https://www.sqlalchemy.org/) (ORM) with SQLite/PostgreSQL support.
- **Web Scraping**: [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) & `aiohttp`.
- **Scheduling**: [APScheduler](https://apscheduler.readthedocs.io/) for periodic background checks.
- **Security**: [Fernet Encryption](https://cryptography.io/en/latest/fernet/) for secure credential storage.
- **Admin Interface**: [Flask](https://flask.palletsprojects.com/) for the management dashboard.

---

## 🛠 Installation & Setup

### Option A — install as a package

```bash
pip install moodle-telegram-bot
moodle-bot              # or: python -m moodle_telegram_bot
```

> Until the first PyPI release you can install straight from GitHub:
> `pip install "git+https://github.com/abodjmal2004/moodle-telegram-bot.git"`

### Option B — run from source (development)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/abodjmal2004/moodle-telegram-bot.git
   cd moodle-telegram-bot
   ```

2. **Create a virtual environment and install the project**:
   ```bash
   python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -e ".[dev]"          # or: pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

4. **Run the bot**:
   ```bash
   moodle-bot                       # installed console script
   python -m moodle_telegram_bot    # module entry point
   python main.py                   # thin compatibility wrapper
   ```

### Configuration

All settings are read from environment variables (or `.env`):

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `BOT_TOKEN` | ✅ | — | Telegram bot token from [@BotFather](https://t.me/BotFather) |
| `ENCRYPTION_KEY` | ✅ | generated | Fernet key used to encrypt Moodle credentials (`openssl rand -base64 32`) |
| `ADMIN_IDS` | — | empty | Comma-separated Telegram IDs of bot administrators |
| `DATABASE_URL` | — | `sqlite:///bot.db` | SQLAlchemy URL (SQLite, PostgreSQL, MySQL) |
| `BASE_URL` | — | `https://moodle.alaqsa.edu.ps` | Moodle instance to scrape |
| `SMTP_HOST` / `SMTP_PORT` | — | `smtp.gmail.com` / `465` | SMTP server for email notifications |
| `SMTP_USER` / `SMTP_PASSWORD` | — | empty | SMTP credentials (use a Gmail App Password) |
| `NOTIFICATION_CHECK_INTERVAL_MINUTES` | — | `20` | How often the notification job scans Moodle |
| `NOTIFICATION_CONCURRENCY` | — | `3` | Parallel Moodle sessions during a scan |
| `FEATURES_<NAME>` | — | `1` | Per-feature switch, e.g. `FEATURES_NOTIFICATIONS=0` |

Available feature flags: `courses`, `content`, `news`, `assignments`, `deadlines`, `grades`, `notifications`, `per_course_notif`, `email_notifications`, `auto_relogin`, `rate_limit`, `admin_panel`.

---

## 🏗 Architecture

```
moodle-telegram-bot/
├── moodle_telegram_bot/
│   ├── app.py              # Application builder, handler registration, polling loop
│   ├── config.py           # .env based settings + feature flags
│   ├── __main__.py         # `python -m moodle_telegram_bot`
│   ├── handlers/           # auth, tasks (courses/grades), preferences, notifications, admin
│   ├── services/           # moodle_scraper (aiohttp + BeautifulSoup), notifier, email, sessions
│   ├── middlewares/        # per-user rate limiting
│   ├── database/           # SQLAlchemy models (users, seen_items, course_prefs, admins)
│   └── utils/              # HTML escaping, rich-text entities, emoji messages
├── tests/                  # pytest suite (SQLite temp files, no network)
├── main.py                 # backwards-compatible entry point
└── pyproject.toml          # PEP 621 metadata, dependencies, ruff & pytest config
```

Request flow: a Telegram update passes the global gate in `app.py` (maintenance
mode → feature flags → rate limiting) and is then routed to a handler. Handlers
talk to Moodle through `services/moodle_client.py`, which wraps an async
`MoodleClient` session per user; credentials are decrypted on demand and stored
encrypted with Fernet. A background job (`services/notifier.py`) periodically
scans every logged-in user's courses and records what was already announced in
the `seen_items` table to avoid duplicate notifications.

---

## 🔒 Security & Privacy

This project takes security seriously. All sensitive user credentials (like Moodle passwords) are encrypted before being stored in the database. The `ENCRYPTION_KEY` in your `.env` file is used to secure this data. **Never share your `.env` file or commit it to version control.**

Found a vulnerability? Please follow [SECURITY.md](SECURITY.md) instead of opening a public issue.

---

## 🤝 Contributing

Contributions of all sizes are welcome — bug reports, documentation, new
commands, translations. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md), then run the checks before opening a PR:

```bash
pip install -e ".[dev]"
ruff check .
pytest -q
```

---

## 👨‍💻 Developer

**Abodjmal** — Software Developer  

Passionate about building modern applications, clean architecture, and smooth user experiences.

### 🌐 Connect With Me

[![Telegram](https://img.shields.io/badge/Telegram-Contact-blue?logo=telegram)](https://t.me/xw_25aa)
[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?logo=instagram&logoColor=white)](https://instagram.com/xw_.0)
[![GitHub](https://img.shields.io/badge/GitHub-abodjmal2004-black?logo=github)](https://github.com/abodjmal2004)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Developed with ❤️ for Students.
</p>
