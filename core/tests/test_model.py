"""Tests for the rules of the shared model (layer 1)."""

from pitwiz_core.model import DataSource, EventSession, SessionType
from sqlalchemy.orm import Session


def test_session_can_be_saved(db_session: Session) -> None:
    # Arrange: create an EventSession object with its required fields
    event = EventSession(
        source=DataSource.F1,
        season_year=2021,
        event_name="French Grand Prix",
        session_type=SessionType.QUALIFYING,
    )

    # Act: add it to db_session, then commit
    db_session.add(event)
    db_session.commit()

    # Assert: the database gave it an id
    assert event.id is not None
