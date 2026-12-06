"""Database layer tests running against a throw-away SQLite file."""
import pytest
from sqlalchemy.exc import IntegrityError

from moodle_telegram_bot.database.models import (
    Base,
    BotAdmin,
    BotSetting,
    CoursePref,
    SeenItem,
    User,
    init_db,
)


@pytest.fixture()
def session(sqlite_url):
    Session = init_db(sqlite_url)
    db = Session()
    try:
        yield db
    finally:
        db.close()


def test_init_db_creates_all_tables(sqlite_url):
    Session = init_db(sqlite_url)
    engine = Session.kw["bind"]
    tables = set(Base.metadata.tables)
    assert {"users", "seen_items", "course_prefs", "bot_admins", "bot_settings"} <= tables
    assert engine.dialect.name == "sqlite"


def test_user_telegram_id_is_unique(session):
    session.add(User(telegram_id=1, full_name="A"))
    session.commit()
    session.add(User(telegram_id=1, full_name="B"))
    with pytest.raises(IntegrityError):
        session.commit()
    session.rollback()


def test_seen_item_unique_per_user_type_key(session):
    session.add(SeenItem(user_id=1, item_type="assignment", item_key="42"))
    session.commit()
    session.add(SeenItem(user_id=1, item_type="assignment", item_key="42"))
    with pytest.raises(IntegrityError):
        session.commit()
    session.rollback()
    # A different item type for the same key is allowed.
    session.add(SeenItem(user_id=1, item_type="announcement", item_key="42"))
    session.commit()
    assert session.query(SeenItem).count() == 2


def test_course_pref_roundtrip(session):
    session.add(CoursePref(user_id=1, course_id="12", course_name="Math", notif_enabled=False))
    session.commit()
    pref = session.query(CoursePref).filter_by(user_id=1, course_id="12").one()
    assert pref.course_name == "Math"
    assert pref.notif_enabled is False


def test_bot_settings_and_admins(session):
    session.add(BotSetting(key="maintenance_mode", value="1"))
    session.add(BotAdmin(telegram_id=555))
    session.commit()
    assert session.query(BotSetting).filter_by(key="maintenance_mode").one().value == "1"
    assert session.query(BotAdmin).filter_by(telegram_id=555).one().id
