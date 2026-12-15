"""F1 adapter built on the FastF1 library (layer 1).

Loads a session and converts it into the shared lap format.
"""

import pandas as pd
from pandas.api.typing import NaTType


def _seconds_or_none(value: pd.Timedelta | NaTType) -> float | None:
    """Return a FastF1 duration in seconds, or None if it is missing."""
    # 1. Is the value missing? Then return None.
    if pd.isna(value):
        return None

    return value.total_seconds()
