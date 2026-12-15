"""Tests for the F1 adapter (layer 1)."""

import pandas as pd
from pitwiz_core.adapters.fastf1 import _seconds_or_none


def test_duration_becomes_seconds() -> None:
    value = pd.Timedelta(seconds=90.543)

    result = _seconds_or_none(value)

    assert result == 90.543


def test_missing_duration_becomes_none() -> None:
    result = _seconds_or_none(pd.NaT)

    assert result is None
