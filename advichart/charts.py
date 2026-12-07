"""Chart classes: an abstract BaseChart and four concrete subclasses."""

from __future__ import annotations

from abc import ABC, abstractmethod
from itertools import combinations, product
from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd

from .profile import DataProfile

#: A categorical column with more distinct values than this is too crowded for a bar chart.
MAX_CATEGORIES = 20


def _usable_rows(data: pd.DataFrame, names: list) -> pd.DataFrame:
    """Keep complete rows with finite real numeric values."""
    df = data.loc[:, names].dropna()
    for name in names:
        if pd.api.types.is_numeric_dtype(df[name]) and not pd.api.types.is_bool_dtype(df[name]):
            df = df.loc[~df[name].isin([float("inf"), float("-inf")])]
    return df


def _quality(profile: DataProfile, names: list) -> float:
    """Score zero for unusable data; otherwise penalize incomplete rows."""
    rows = len(profile.data)
    if rows == 0 or not names:
        return 0.0
    usable = len(_usable_rows(profile.data, names))
    if not usable:
        return 0.0
    return 0.5 + 0.5 * usable / rows


class BaseChart(ABC):
    """Abstract base class for every chart AdviChart can draw.

    Subclasses implement :meth:`draw`, plus the static methods
    :meth:`columns_for` and :meth:`score` that the advisor uses to rank them.

    Args:
        data: Source DataFrame.
        columns: Names of the columns to plot.
        title: Optional chart title; a default is generated when omitted.

    Raises:
        TypeError: If ``data`` is not a DataFrame.
        ValueError: If ``columns`` is empty or names a missing column.
    """

    def __init__(
        self, data: pd.DataFrame, columns: list, title: Optional[str] = None
    ) -> None:
        """Validate the inputs and store the data, columns and title."""
        if not isinstance(data, pd.DataFrame):
            raise TypeError("data must be a pandas DataFrame")
        if not data.columns.is_unique:
            raise ValueError("DataFrame column labels must be unique")
        if isinstance(columns, (str, bytes)):
            raise TypeError("columns must be a sequence of column labels, not a string")
        columns = list(columns)
        if len(set(columns)) != len(columns):
            raise ValueError("chart columns must be distinct")
        if not columns:
            raise ValueError("columns must not be empty")
        missing = [c for c in columns if c not in data.columns]
        if missing:
            raise ValueError(f"columns not found in data: {missing}")
        self._data = data
        self._columns = columns
        self._title = title or " vs ".join(str(c) for c in columns)
        self._figure = None

    @property
    def title(self) -> str:
        """The chart title."""
        return self._title

    @abstractmethod
    def draw(self) -> None:
        """Render the chart into ``self._figure``."""

    @staticmethod
    @abstractmethod
    def columns_for(profile: DataProfile) -> list:
        """Return the column names this chart would use, or ``[]`` if unsuitable."""

    @staticmethod
    @abstractmethod
    def score(profile: DataProfile) -> float:
        """Return how well this chart fits ``profile`` (0 = not at all, 1 = ideal)."""

    def save(self, path: str) -> None:
