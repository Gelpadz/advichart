"""Shared test setup for AdviChart."""

import matplotlib

matplotlib.use("Agg")  # draw without opening a window

import matplotlib.pyplot as plt
import pandas as pd
import pytest


@pytest.fixture(autouse=True)
def close_figures():
    """Close every figure after each test so memory is freed."""
    yield
    plt.close("all")


@pytest.fixture
def sales_df():
    """A small table with a date, a category, and two numeric columns."""
    return pd.DataFrame({
        "month": pd.to_datetime(["2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01"]),
        "region": ["North", "South", "North", "South"],
        "sales": [120, 150, 170, 210],
        "cost": [80, 90, 100, 130],
    })
