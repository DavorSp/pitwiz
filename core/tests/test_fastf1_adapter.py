"""Tests for the F1 adapter (layer 1)."""

import pandas as pd
import pytest
from pitwiz_core.adapters.fastf1 import _int_or_none, _seconds_or_none


def test_duration_becomes_seconds() -> None:
    value = pd.Timedelta(seconds=90.543)

    result = _seconds_or_none(value)

    assert result == 90.543


def test_missing_duration_becomes_none() -> None:
    result = _seconds_or_none(pd.NaT)

    assert result is None


def test_whole_number_float_becomes_int() -> None:
    result = _int_or_none(3.0)

    assert result == 3
    assert isinstance(result, int)


def test_missing_number_becomes_none() -> None:
    result = _int_or_none(float("nan"))

    assert result is None


def test_fractional_number_raises() -> None:
    with pytest.raises(ValueError, match="3.5"):
        _int_or_none(3.5)
