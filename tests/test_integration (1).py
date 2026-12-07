"""Tests that check how the classes work together, end to end."""

import matplotlib

matplotlib.use("Agg")

import numpy as np
import pandas as pd
import pytest

from advichart import (
    BarChart,
    BaseChart,
    ChartAdvisor,
    DataProfile,
    HistogramChart,
    LineChart,
    Recommendation,
    ScatterChart,
)


def make_df(rows=30):
    rng = np.random.default_rng(0)
    return pd.DataFrame(
        {
            "day": pd.date_range("2026-01-01", periods=rows),
            "team": ["A", "B", "C"] * (rows // 3),
            "score": rng.normal(50, 10, rows),
            "hours": rng.normal(5, 1, rows),
        }
    )


def test_advisor_owns_profile_with_column_infos():
    advisor = ChartAdvisor(make_df())
    assert isinstance(advisor.profile, DataProfile)
    assert len(advisor.profile) == 4


def test_recommendations_point_to_chart_classes():
    for rec in ChartAdvisor(make_df()).recommend(top_n=4):
        assert isinstance(rec, Recommendation)
        assert issubclass(rec.chart_class, BaseChart)
        assert rec.score == pytest.approx(rec.chart_class.score(DataProfile(make_df())))


def test_every_recommendation_builds_and_draws(tmp_path):
    df = make_df()
    for i, rec in enumerate(ChartAdvisor(df).recommend(top_n=4)):
        chart = rec.chart_class(df, rec.columns)
        out = tmp_path / f"{i}.png"
        chart.save(str(out))
        assert out.stat().st_size > 0


def test_expected_ranking_for_mixed_data():
    kinds = [r.chart_type for r in ChartAdvisor(make_df()).recommend(top_n=4)]
    assert kinds == ["line", "bar", "scatter", "histogram"]


def test_numeric_only_data_prefers_scatter():
    df = make_df()[["score", "hours"]]
    kinds = [r.chart_type for r in ChartAdvisor(df).recommend(top_n=4)]
    assert kinds[0] == "scatter" and "line" not in kinds and "bar" not in kinds


def test_categories_only_gives_bar_chart_of_counts():
    df = pd.DataFrame({"colour": ["r", "g", "b", "r", "g", "r"]})
    top = ChartAdvisor(df).recommend(1)[0]
    assert top.chart_type == "bar" and top.columns == ["colour"]


def test_too_many_categories_is_not_a_bar_chart():
    df = pd.DataFrame({"id": [f"id{i}" for i in range(50)], "v": range(50)})
    assert "bar" not in [r.chart_type for r in ChartAdvisor(df).recommend(top_n=4)]


def test_missing_values_do_not_break_drawing(tmp_path):
    df = make_df()
    df.loc[::4, "score"] = np.nan
    chart = ChartAdvisor(df).auto_plot()
    chart.save(str(tmp_path / "gaps.png"))
    assert (tmp_path / "gaps.png").exists()


def test_custom_chart_joins_the_ranking_and_can_win():
    class AlwaysBest(BaseChart):
        @staticmethod
        def columns_for(profile):
            return [profile.columns[0].name]

        @staticmethod
        def score(profile):
            return 1.0

        def draw(self):
            self._finish(self._new_axes())

    advisor = ChartAdvisor(make_df())
    advisor.register_chart(AlwaysBest)
    assert advisor.recommend(1)[0].chart_type == "alwaysbest"
    assert isinstance(advisor.auto_plot(), AlwaysBest)


def test_two_advisors_do_not_share_registered_charts():
    class Extra(BaseChart):
        @staticmethod
        def columns_for(profile):
            return [profile.columns[0].name]

        @staticmethod
        def score(profile):
            return 0.99

        def draw(self):
            self._finish(self._new_axes())

    first, second = ChartAdvisor(make_df()), ChartAdvisor(make_df())
    first.register_chart(Extra)
    assert "extra" in [r.chart_type for r in first.recommend(5)]
    assert "extra" not in [r.chart_type for r in second.recommend(5)]


def test_bar_chart_with_number_shows_category_means():
    df = pd.DataFrame({"g": ["a", "a", "b", "b"], "v": [1, 3, 10, 20]})
    chart = BarChart(df, ["g", "v"])
    chart.draw()
    heights = [p.get_height() for p in chart._figure.axes[0].patches]
    assert heights == [2.0, 15.0]


def test_chart_types_are_distinct_subclasses():
    for cls in (BarChart, LineChart, ScatterChart, HistogramChart):
        assert issubclass(cls, BaseChart) and cls is not BaseChart
