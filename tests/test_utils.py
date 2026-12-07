import matplotlib

matplotlib.use("Agg")

import pandas as pd
import pytest

from advichart import (
    ChartAdvisor,
    LineChart,
    missing_columns,
    plot_best,
    profile_table,
    quick_advice,
)


@pytest.fixture
def df():
    return pd.DataFrame(
        {
            "date": pd.date_range("2026-01-01", periods=4, freq="MS"),
            "region": ["N", "S", "N", "S"],
            "sales": [10.0, None, 12.0, 14.0],
        }
    )


def test_profile_table_shape_and_values(df):
    table = profile_table(df)
    assert list(table.columns) == ["name", "kind", "missing", "unique"]
    assert len(table) == 3
    sales = table[table["name"] == "sales"].iloc[0]
    assert sales["kind"] == "numeric" and sales["missing"] == 1


def test_quick_advice_matches_advisor(df):
    assert quick_advice(df) == ChartAdvisor(df).explain()


def test_plot_best_returns_and_saves(df, tmp_path):
    out = tmp_path / "best.png"
    chart = plot_best(df, str(out))
    assert isinstance(chart, LineChart)
    assert out.exists() and out.stat().st_size > 0


def test_plot_best_without_path(df):
    assert plot_best(df).title == "date vs sales"


def test_plot_best_raises_when_nothing_fits():
    only_dates = pd.DataFrame({"d": pd.date_range("2026-01-01", periods=3)})
    with pytest.raises(ValueError):
        plot_best(only_dates)


def test_missing_columns_default_and_threshold(df):
    assert missing_columns(df) == ["sales"]
    assert missing_columns(df, threshold=0.5) == []


def test_missing_columns_validation_and_empty():
    with pytest.raises(ValueError):
        missing_columns(pd.DataFrame({"a": [1]}), threshold=2)
    assert missing_columns(pd.DataFrame({"a": []})) == []
