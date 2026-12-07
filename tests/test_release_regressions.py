"""Regression tests for release-readiness issues."""
import pandas as pd
import pytest

from advichart import (
    BarChart, BaseChart, ChartAdvisor, DataProfile, HistogramChart,
    LineChart, missing_columns, plot_best,
)


def test_empty_rows_have_no_recommendation():
    df = pd.DataFrame({"x": pd.Series([], dtype=float)})
    assert ChartAdvisor(df).recommend() == []
    with pytest.raises(ValueError, match="No suitable"):
        plot_best(df)


def test_all_missing_numeric_has_no_recommendation():
    assert ChartAdvisor(pd.DataFrame({"x": [float("nan")] * 3})).recommend() == []


def test_histogram_filters_infinite_values(tmp_path):
    df = pd.DataFrame({"x": [1.0, float("inf"), 2.0, float("-inf")]})
    chart = plot_best(df, tmp_path / "hist.png")
    assert isinstance(chart, HistogramChart)
    assert (tmp_path / "hist.png").stat().st_size > 0
    assert sum(p.get_height() for p in chart._figure.axes[0].patches) == 2


def test_uses_later_numeric_column_when_first_is_unusable():
    df = pd.DataFrame({"empty": [float("nan")] * 2, "good": [1, 2]})
    assert ChartAdvisor(df).recommend(1)[0].columns == ["good"]


def test_no_scatter_for_disjoint_rows():
    df = pd.DataFrame({"a": [1, None], "b": [None, 2]})
    assert "scatter" not in [r.chart_type for r in ChartAdvisor(df).recommend(4)]


def test_bar_falls_back_to_counts():
    df = pd.DataFrame({"g": ["a", "b"], "v": [float("nan")] * 2})
    assert ChartAdvisor(df).recommend(1)[0].columns == ["g"]


def test_duplicate_column_labels_rejected():
    with pytest.raises(ValueError, match="unique"):
        DataProfile(pd.DataFrame([[1, 2]], columns=["x", "x"]))


def test_invalid_direct_chart_columns():
    df = pd.DataFrame({"x": [1, 2]})
    with pytest.raises(ValueError, match="expects 2"):
        LineChart(df, ["x"]).draw()
    with pytest.raises(ValueError, match="column kinds"):
        BarChart(df, ["x"]).draw()


def test_missing_columns_rejects_empty_non_dataframe():
    with pytest.raises(TypeError):
        missing_columns([])


def test_boolean_top_n_is_not_an_integer_count():
    with pytest.raises(ValueError):
        ChartAdvisor(pd.DataFrame({"x": [1, 2]})).recommend(True)


def test_bad_custom_chart_reports_invalid_columns():
    class Broken(BaseChart):
        """Deliberately broken custom chart for validation."""
        @staticmethod
        def score(profile):
            return 0.9
        @staticmethod
        def columns_for(profile):
            return ["not_present"]
        def draw(self):
            pass
    advisor = ChartAdvisor(pd.DataFrame({"x": [1, 2]}))
    advisor.register_chart(Broken)
    with pytest.raises(ValueError, match="invalid columns"):
        advisor.recommend()


def test_nullable_numeric_column_draws():
    df = pd.DataFrame({"x": pd.Series([1, None, 2], dtype="Int64")})
    assert isinstance(plot_best(df), HistogramChart)
