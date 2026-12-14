"""Shared lap format used by every data source (layer 1).

The entities and fields that adapters produce and storage saves.
"""

from datetime import datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, ForeignKey, MetaData, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    metadata = MetaData(
        naming_convention={
            "pk": "pk_%(table_name)s",
            "uq": "uq_%(table_name)s_%(column_0_N_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s",
        }
    )


class DataSource(StrEnum):
    F1 = "f1"
    LMU = "lmu"


class SessionType(StrEnum):
    PRACTICE_1 = "practice_1"
    PRACTICE_2 = "practice_2"
    PRACTICE_3 = "practice_3"
    QUALIFYING = "qualifying"
    SPRINT_QUALIFYING = "sprint_qualifying"
    SPRINT = "sprint"
    RACE = "race"


class EventSession(Base):
    __tablename__ = "event_session"
    __table_args__ = (UniqueConstraint("source", "season_year", "event_name", "session_type"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[DataSource] = mapped_column(
        Enum(DataSource, values_callable=lambda e: [m.value for m in e])
    )
    season_year: Mapped[int]
    round_number: Mapped[int | None]
    event_name: Mapped[str]
    session_type: Mapped[SessionType] = mapped_column(
        Enum(SessionType, values_callable=lambda e: [m.value for m in e])
    )
    start_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    laps: Mapped[list["Lap"]] = relationship(
        back_populates="event_session",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class Lap(Base):
    __tablename__ = "lap"
    __table_args__ = (UniqueConstraint("event_session_id", "driver", "lap_number"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    event_session_id: Mapped[int] = mapped_column(
        ForeignKey("event_session.id", ondelete="CASCADE")
    )
    driver: Mapped[str]
    lap_number: Mapped[int]
    team: Mapped[str]

    lap_time_s: Mapped[float | None]
    sector1_time_s: Mapped[float | None]
    sector2_time_s: Mapped[float | None]
    sector3_time_s: Mapped[float | None]

    stint: Mapped[int | None]
    compound: Mapped[str | None]
    tyre_life_laps: Mapped[int | None]

    is_pit_in_lap: Mapped[bool]
    is_pit_out_lap: Mapped[bool]
    is_deleted: Mapped[bool | None]
    is_accurate: Mapped[bool | None]

    samples_path: Mapped[str | None]

    event_session: Mapped[EventSession] = relationship(back_populates="laps")
