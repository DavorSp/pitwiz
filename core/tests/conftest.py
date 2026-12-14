"""Shared test fixtures for pitwiz_core (layer 1).

Database tests run against the dev Postgres and leave nothing behind.
"""

import os
from collections.abc import Iterator

import pytest
from pitwiz_core.model import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


@pytest.fixture
def db_session() -> Iterator[Session]:
    engine = create_engine(os.environ["DATABASE_URL"])
    with engine.connect() as connection:
        transaction = connection.begin()
        Base.metadata.create_all(connection)
        with Session(bind=connection, join_transaction_mode="create_savepoint") as session:
            yield session
        transaction.rollback()
    engine.dispose()
