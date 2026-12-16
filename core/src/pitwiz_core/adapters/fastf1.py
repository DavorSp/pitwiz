import pandas as pd
from pandas.api.typing import NaTType


def _seconds_or_none(value: pd.Timedelta | NaTType) -> float | None:
    if pd.isna(value):
        return None

    return value.total_seconds()


def _int_or_none(value: float) -> int | None:
    if pd.isna(value):
        return None

    if not value.is_integer():
        raise ValueError(f"Expected a whole number, got {value}")

    return int(value)
