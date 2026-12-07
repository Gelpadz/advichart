"""Helper functions that wrap the main classes for quick, one-line use."""

from __future__ import annotations

from typing import Optional

import pandas as pd

from .advisor import ChartAdvisor
from .charts import BaseChart
from .profile import DataProfile


def profile_table(df: pd.DataFrame) -> pd.DataFrame:
    """Return a DataFrame that summarises every column of ``df``.

    The result has one row per column with the columns ``name``, ``kind``,
    ``missing`` and ``unique``.

    Args:
        df: The DataFrame to profile.

    Returns:
        A new DataFrame describing ``df``.
    """
    rows = [
        {"name": c.name, "kind": c.kind, "missing": c.missing, "unique": c.unique}
        for c in DataProfile(df).columns
    ]
    return pd.DataFrame(rows, columns=["name", "kind", "missing", "unique"])


def quick_advice(df: pd.DataFrame) -> str:
    """Return the advisor's ranked chart suggestions for ``df`` as text.

    Args:
        df: The DataFrame to analyse.

    Returns:
        The same text that :meth:`ChartAdvisor.explain` produces.
    """
    return ChartAdvisor(df).explain()


def plot_best(df: pd.DataFrame, path: Optional[str] = None) -> BaseChart:
    """Draw the best chart for ``df`` and optionally save it to ``path``.

    Args:
        df: The DataFrame to plot.
        path: Optional image file name (for example ``"chart.png"``).

    Returns:
        The drawn chart object.

    Raises:
        ValueError: If no chart type fits the data.
    """
    chart = ChartAdvisor(df).auto_plot()
    if path is not None:
        chart.save(path)
    return chart


def missing_columns(df: pd.DataFrame, threshold: float = 0.0) -> list:
    """List the columns whose share of missing values is above ``threshold``.

    Args:
        df: The DataFrame to check.
        threshold: A share between 0 and 1. ``0.0`` finds every column that
            has at least one missing value.

    Returns:
        Column names, in DataFrame order.

    Raises:
        TypeError: If ``df`` is not a DataFrame.
        ValueError: If the threshold or DataFrame column labels are invalid.
    """
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be between 0 and 1")
    profile = DataProfile(df)
    rows = len(df)
    if rows == 0:
        return []
    return [
        c.name for c in profile.columns if c.missing / rows > threshold
    ]
