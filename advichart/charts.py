"""Chart classes: an abstract BaseChart and four concrete subclasses."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd

from .profile import DataProfile

#: A categorical column with more distinct values than this is too crowded for a bar chart.
MAX_CATEGORIES = 20


def _usable_rows(data, names):
    """Remove rows with missing or infinite numeric values."""
    df = data[names].dropna()
    for name in names:
        if pd.api.types.is_numeric_dtype(df[name]):
            df = df[~df[name].isin([float("inf"), float("-inf")])]
    return df


def _quality(profile: DataProfile, names: list) -> float:
    """Lower the score for missing data and reject unusable columns."""
    rows = len(profile.data)
    if rows == 0 or not names:
        return 0.0
    usable = len(_usable_rows(profile.data, names))
    if usable == 0:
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
        columns = list(columns)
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
        """Draw the chart if needed and write it to ``path``."""
        if self._figure is None:
            self.draw()
        self._figure.savefig(path, bbox_inches="tight")

    def show(self) -> None:
        """Draw the chart if needed and display it."""
        if self._figure is None:
            self.draw()
        plt.show()

    # -- helpers for subclasses ------------------------------------------
    def _new_axes(self):
        """Close any previous figure and return fresh matplotlib axes."""
        if self._figure is not None:
            plt.close(self._figure)
        self._figure, ax = plt.subplots(figsize=(7, 4.5))
        return ax

    def _finish(self, ax) -> None:
        """Apply the title and tidy the layout."""
        ax.set_title(self._title)
        self._figure.tight_layout()

    def __repr__(self) -> str:
        """Return an unambiguous text form of the chart."""
        return f"{type(self).__name__}(columns={self._columns!r}, title={self._title!r})"


class BarChart(BaseChart):
    """Bar chart: category counts, or the mean of a numeric column per category."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick one categorical column and, if present, the first numeric column."""
        cats = [
            c
            for c in profile.columns_of_kind("categorical")
            if 2 <= c.unique <= MAX_CATEGORIES
        ]
        if not cats:
            return []
        names = [cats[0].name]
        nums = profile.columns_of_kind("numeric")
        if nums:
            names.append(nums[0].name)
        return names

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high for a category plus a number, lower for a category alone."""
        names = BarChart.columns_for(profile)
        if not names:
            return 0.0
        base = 0.9 if len(names) == 2 else 0.55
        return round(base * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw category counts, or the mean of the numeric column per category."""
        df = _usable_rows(self._data, self._columns)
        cat = self._columns[0]
        ax = self._new_axes()
        if len(self._columns) == 2:
            value = self._columns[1]
            series = df.groupby(cat, observed=True)[value].mean()
            ax.set_ylabel(f"Mean of {value}")
        else:
            series = df[cat].value_counts()
            ax.set_ylabel("Count")
        ax.bar([str(i) for i in series.index], series.to_numpy())
        ax.set_xlabel(str(cat))
        ax.tick_params(axis="x", rotation=30)
        self._finish(ax)


class LineChart(BaseChart):
    """Line chart of a numeric column over a datetime column."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first datetime column and the first numeric column."""
        dates = profile.columns_of_kind("datetime")
        nums = profile.columns_of_kind("numeric")
        if dates and nums:
            return [dates[0].name, nums[0].name]
        return []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high when a datetime and a numeric column both exist."""
        names = LineChart.columns_for(profile)
        if not names:
            return 0.0
        return round(0.95 * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw the numeric column over time, sorted by date."""
        x, y = self._columns[0], self._columns[1]
        df = _usable_rows(self._data, [x, y]).sort_values(x)
        ax = self._new_axes()
        ax.plot(df[x], df[y])
        ax.set_xlabel(str(x))
        ax.set_ylabel(str(y))
        ax.tick_params(axis="x", rotation=30)
        self._finish(ax)


class ScatterChart(BaseChart):
    """Scatter plot of two numeric columns."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first two numeric columns."""
        nums = profile.columns_of_kind("numeric")
        return [nums[0].name, nums[1].name] if len(nums) >= 2 else []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high when at least two numeric columns exist."""
        names = ScatterChart.columns_for(profile)
        if not names:
            return 0.0
        return round(0.85 * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw one point per row, ignoring rows with gaps."""
        x, y = self._columns[0], self._columns[1]
        df = _usable_rows(self._data, [x, y])
        ax = self._new_axes()
        ax.scatter(df[x], df[y], alpha=0.7)
        ax.set_xlabel(str(x))
        ax.set_ylabel(str(y))
        self._finish(ax)


class HistogramChart(BaseChart):
    """Histogram showing the distribution of one numeric column."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first numeric column."""
        nums = profile.columns_of_kind("numeric")
        return [nums[0].name] if nums else []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score higher when it is the only numeric column."""
        names = HistogramChart.columns_for(profile)
        if not names:
            return 0.0
        only_one = len(profile.columns_of_kind("numeric")) == 1
        base = 0.7 if only_one else 0.5
        return round(base * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw the distribution of the numeric column."""
        col = self._columns[0]
        values = _usable_rows(self._data, [col])[col].to_numpy(dtype=float)
        ax = self._new_axes()
        ax.hist(values, bins="auto", edgecolor="white")
        ax.set_xlabel(str(col))
        ax.set_ylabel("Frequency")
        self._finish(ax)
