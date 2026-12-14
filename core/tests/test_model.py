"""Tests for the rules of the shared model (layer 1)."""

import pytest
from pitwiz_core.model import DataSource, EventSession, SessionType
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


def test_session_can_be_saved(db_session: Session) -> None:
    event = EventSession(
        source=DataSource.F1,
        season_year=2021,
        event_name="French Grand Prix",
        session_type=SessionType.QUALIFYING,
    )

    db_session.add(event)
    db_session.commit()

    assert event.id is not None


def test_duplicate_session_is_rejected(db_session: Session) -> None:
    first = EventSession(
        source=DataSource.F1,
        season_year=2021,
        event_name="French Grand Prix",
        session_type=SessionType.QUALIFYING,
    )
    second = EventSession(
        source=DataSource.F1,
        season_year=2021,
        event_name="French Grand Prix",
        session_type=SessionType.QUALIFYING,
    )

    db_session.add(first)
    db_session.commit()

    db_session.add(second)
    with pytest.raises(IntegrityError):
        db_session.commit()
