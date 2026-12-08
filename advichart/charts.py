"""Chart classes: an abstract BaseChart and four concrete subclasses."""

from abc import ABC, abstractmethod

import matplotlib.pyplot as plt
import pandas as pd

from .profile import DataProfile

#: A categorical column with more distinct values than this is too crowded for a bar chart.
MAX_CATEGORIES = 20


def _usable_rows(data, names):
    """Keep complete rows with finite real numeric values."""
    df = data.loc[:, names].dropna()
    for name in names:
        if pd.api.types.is_numeric_dtype(df[name]) and not pd.api.types.is_bool_dtype(df[name]):
            df = df.loc[~df[name].isin([float("inf"), float("-inf")])]
    return df


def _quality(profile, names):
    """Score zero for unusable data; otherwise penalize incomplete rows."""
    rows = len(profile.data)
    if rows == 0 or not names:
        return 0.0
    usable = len(_usable_rows(profile.data, names))
    if not usable:
        return 0.0
    return 0.5 + 0.5 * usable / rows


class BaseChart(ABC):
    """Parent class for all chart types."""

    def __init__(self, data, columns, title=None):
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
        for col in columns:
            if col not in data.columns:
                raise ValueError(f"Column not found: {col}")
        self._data = data
        self._columns = columns
        if title:
            self._title = title
        else:
            self._title = " vs ".join(map(str, columns))
        self._figure = None

    @property
    def title(self):
        """The chart title."""
        return self._title

    @abstractmethod
    def draw(self):
        """Render the chart into ``self._figure``."""

    @staticmethod
    @abstractmethod
    def columns_for(profile):
        """Return the column names this chart would use, or ``[]`` if unsuitable."""

    @staticmethod
    @abstractmethod
    def score(profile):
        """Return how well this chart fits ``profile`` (0 = not at all, 1 = ideal)."""

    def save(self, path):
        """Draw the chart if needed and write it to ``path``."""
        if self._figure is None:
            self.draw()
        self._figure.savefig(path, bbox_inches="tight")

    def show(self):
        """Draw the chart if needed and display it."""
        if self._figure is None:
            self.draw()
        plt.show()

    # -- helpers for subclasses ------------------------------------------
    def _plot_rows(self, kinds):
        """Validate built-in chart inputs and return the usable rows."""
        if len(self._columns) != len(kinds):
            raise ValueError(f"{type(self).__name__} expects {len(kinds)} column(s)")

