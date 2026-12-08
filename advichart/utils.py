"""Helper functions that wrap the main classes for quick, one-line use."""

import pandas as pd

from .advisor import ChartAdvisor
from .profile import DataProfile


def profile_table(df):
    """Return a table of column types and counts."""
    rows = []
    profile = DataProfile(df)
    for col in profile.columns:
        rows.append({
            "name": col.name,
            "kind": col.kind,
            "missing": col.missing,
            "unique": col.unique,
        })
    return pd.DataFrame(rows, columns=["name", "kind", "missing", "unique"])


def quick_advice(df):
    """Return chart suggestions as text."""
    return ChartAdvisor(df).explain()


def plot_best(df, path=None):
    """Draw the best chart and save it if a path is given."""
    chart = ChartAdvisor(df).auto_plot()
    if path is not None:
        chart.save(path)
    return chart


def missing_columns(df, threshold=0.0):
    """List columns whose missing-value ratio exceeds the threshold."""
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be between 0 and 1")
    profile = DataProfile(df)
    rows = len(df)
    if rows == 0:
        return []
    result = []
    for col in profile.columns:
        if col.missing / rows > threshold:
            result.append(col.name)
    return result

