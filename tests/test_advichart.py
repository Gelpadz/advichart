"""Unit tests for AdviChart (Phase 3).

Run from the project folder with:  python -m pytest tests -v
"""

import pandas as pd
import pytest

from advichart import (
    BarChart, BaseChart, ChartAdvisor, ColumnInfo, DataProfile,
    HistogramChart, LineChart, Recommendation, ScatterChart,
)


# ---------------------------------------------------------------- ColumnInfo
class TestColumnInfo:
    def test_stores_and_exposes_values(self):
        col = ColumnInfo("age", "numeric", missing=1, unique=5)
        assert (col.name, col.kind, col.missing, col.unique) == ("age", "numeric", 1, 5)

    def test_is_numeric(self):
        assert ColumnInfo("a", "numeric", 0, 1).is_numeric()
        assert not ColumnInfo("a", "categorical", 0, 1).is_numeric()

    def test_rejects_unknown_kind(self):
        with pytest.raises(ValueError):
            ColumnInfo("a", "banana", 0, 0)

    def test_rejects_negative_counts(self):
        with pytest.raises(ValueError):
            ColumnInfo("a", "numeric", -1, 0)

    def test_equality_and_hash(self):
        a = ColumnInfo("a", "numeric", 0, 3)
        b = ColumnInfo("a", "numeric", 0, 3)
        assert a == b
        assert hash(a) == hash(b)
        assert a != ColumnInfo("a", "categorical", 0, 3)

    def test_repr_mentions_name(self):
        assert "age" in repr(ColumnInfo("age", "numeric", 0, 1))


# ---------------------------------------------------------------- DataProfile
class TestDataProfile:
    def test_detects_each_kind(self, sales_df):
        profile = DataProfile(sales_df)
        kinds = {c.name: c.kind for c in profile.columns}
        assert kinds == {
            "month": "datetime", "region": "categorical",
            "sales": "numeric", "cost": "numeric",
        }

    def test_boolean_counts_as_categorical(self):
        profile = DataProfile(pd.DataFrame({"flag": [True, False, True]}))
        assert profile.columns[0].kind == "categorical"

    def test_counts_missing_and_unique(self):
        df = pd.DataFrame({"x": [1.0, 1.0, None, 3.0]})
        col = DataProfile(df).columns[0]
        assert col.missing == 1
        assert col.unique == 2

    def test_columns_of_kind(self, sales_df):
        names = [c.name for c in DataProfile(sales_df).columns_of_kind("numeric")]
        assert names == ["sales", "cost"]

    def test_len_and_data(self, sales_df):
        profile = DataProfile(sales_df)
        assert len(profile) == 4
        assert profile.data is sales_df

    def test_summary_lists_every_column(self, sales_df):
        text = DataProfile(sales_df).summary()
        assert "4 rows x 4 columns" in text
        for name in sales_df.columns:
            assert name in text

    def test_rejects_non_dataframe(self):
        with pytest.raises(TypeError):
            DataProfile([1, 2, 3])

    def test_rejects_empty_dataframe(self):
        with pytest.raises(ValueError):
            DataProfile(pd.DataFrame())

    def test_columns_returns_a_copy(self, sales_df):
        profile = DataProfile(sales_df)
        profile.columns.clear()
        assert len(profile.columns) == 4


# ------------------------------------------------------------- Recommendation
class TestRecommendation:
    def make(self, score, chart="bar"):
        return Recommendation(chart, ["a"], score, "because")

    def test_properties(self):
        rec = Recommendation("line", ["m", "s"], 0.9, "trend", BarChart)
        assert rec.chart_type == "line"
        assert rec.columns == ["m", "s"]
        assert rec.score == 0.9
        assert rec.reason == "trend"
        assert rec.chart_class is BarChart

    def test_orders_by_score(self):
        low, high = self.make(0.2), self.make(0.9)
        assert low < high
        assert sorted([high, low]) == [low, high]

    def test_equality_and_hash(self):
        assert self.make(0.5) == self.make(0.5)
        assert hash(self.make(0.5)) == hash(self.make(0.5))
        assert self.make(0.5) != self.make(0.6)

    @pytest.mark.parametrize("bad", [-0.1, 1.1])
    def test_rejects_score_out_of_range(self, bad):
        with pytest.raises(ValueError):
            self.make(bad)

    def test_columns_returns_a_copy(self):
        rec = self.make(0.5)
        rec.columns.append("zzz")
        assert rec.columns == ["a"]

    def test_repr(self):
        assert "bar" in repr(self.make(0.5))


# --------------------------------------------------------------------- Charts
class TestCharts:
    def test_base_chart_cannot_be_created_directly(self, sales_df):
        with pytest.raises(TypeError):
            BaseChart(sales_df, ["sales"])

    def test_columns_chosen_by_each_chart(self, sales_df):
        profile = DataProfile(sales_df)
        assert BarChart.columns_for(profile) == ["region", "sales"]
        assert LineChart.columns_for(profile) == ["month", "sales"]
        assert ScatterChart.columns_for(profile) == ["sales", "cost"]
        assert HistogramChart.columns_for(profile) == ["sales"]

    def test_scores_stay_between_0_and_1(self, sales_df):
        profile = DataProfile(sales_df)
        for chart in (BarChart, LineChart, ScatterChart, HistogramChart):
            assert 0.0 < chart.score(profile) <= 1.0

    def test_unsuitable_data_scores_zero(self):
        profile = DataProfile(pd.DataFrame({"name": ["a", "b", "c"]}))
        assert LineChart.score(profile) == 0.0
        assert ScatterChart.score(profile) == 0.0
        assert HistogramChart.score(profile) == 0.0

    def test_missing_values_lower_the_score(self):
        clean = DataProfile(pd.DataFrame({"x": [1, 2, 3, 4]}))
        gappy = DataProfile(pd.DataFrame({"x": [1, None, None, 4]}))
        assert HistogramChart.score(gappy) < HistogramChart.score(clean)

    def test_too_many_categories_rules_out_bar_chart(self):
        df = pd.DataFrame({"name": [f"n{i}" for i in range(30)]})
        assert BarChart.score(DataProfile(df)) == 0.0

    @pytest.mark.parametrize("chart_class, cols", [
        (BarChart, ["region", "sales"]),
        (BarChart, ["region"]),
        (LineChart, ["month", "sales"]),
        (ScatterChart, ["sales", "cost"]),
        (HistogramChart, ["sales"]),
    ])
    def test_draw_creates_a_figure(self, sales_df, chart_class, cols):
        chart = chart_class(sales_df, cols)
        chart.draw()
        assert chart._figure is not None

    def test_default_title_comes_from_columns(self, sales_df):
        assert ScatterChart(sales_df, ["sales", "cost"]).title == "sales vs cost"

    def test_custom_title(self, sales_df):
        assert HistogramChart(sales_df, ["sales"], title="My title").title == "My title"

    def test_rejects_bad_inputs(self, sales_df):
        with pytest.raises(TypeError):
            HistogramChart([1, 2, 3], ["x"])
        with pytest.raises(ValueError):
            HistogramChart(sales_df, [])
        with pytest.raises(ValueError):
            HistogramChart(sales_df, ["nope"])

    def test_save_writes_a_png(self, sales_df, tmp_path):
        out = tmp_path / "chart.png"
        HistogramChart(sales_df, ["sales"]).save(str(out))
        assert out.exists() and out.stat().st_size > 0

    def test_repr_names_the_class(self, sales_df):
        assert "HistogramChart" in repr(HistogramChart(sales_df, ["sales"]))


# ----------------------------------------------------------------- ChartAdvisor
class TestChartAdvisor:
    def test_recommend_is_ranked_best_first(self, sales_df):
        recs = ChartAdvisor(sales_df).recommend(top_n=4)
        scores = [r.score for r in recs]
        assert scores == sorted(scores, reverse=True)
        assert recs[0].chart_type == "line"

    def test_top_n_limits_results(self, sales_df):
        assert len(ChartAdvisor(sales_df).recommend(top_n=2)) == 2

    @pytest.mark.parametrize("bad", [0, -1, 2.5, "3"])
    def test_rejects_bad_top_n(self, sales_df, bad):
        with pytest.raises(ValueError):
            ChartAdvisor(sales_df).recommend(top_n=bad)

    def test_recommendations_carry_a_reason_and_chart_class(self, sales_df):
        rec = ChartAdvisor(sales_df).recommend()[0]
        assert rec.reason
        assert issubclass(rec.chart_class, BaseChart)

    def test_explain_lists_numbered_ideas(self, sales_df):
        text = ChartAdvisor(sales_df).explain()
        assert "1. line" in text

    def test_auto_plot_draws_the_top_chart(self, sales_df):
        chart = ChartAdvisor(sales_df).auto_plot()
        assert isinstance(chart, LineChart)
        assert chart._figure is not None

    def test_no_suitable_chart(self):
        df = pd.DataFrame({"name": [f"n{i}" for i in range(30)]})
        advisor = ChartAdvisor(df)
        assert advisor.recommend() == []
        assert "No suitable chart" in advisor.explain()
        with pytest.raises(ValueError):
            advisor.auto_plot()

    def test_register_chart_adds_a_custom_chart(self, sales_df):
        class AlwaysBest(BaseChart):
            @staticmethod
            def columns_for(profile):
                return ["sales"]

            @staticmethod
            def score(profile):
                return 1.0

            def draw(self):
                self._new_axes()

        advisor = ChartAdvisor(sales_df)
        advisor.register_chart(AlwaysBest)
        assert advisor.recommend(top_n=1)[0].chart_type == "alwaysbest"

    def test_register_chart_rejects_wrong_types(self, sales_df):
        advisor = ChartAdvisor(sales_df)
        with pytest.raises(TypeError):
            advisor.register_chart(int)
        with pytest.raises(TypeError):
            advisor.register_chart(BaseChart)  # still abstract

    def test_profile_is_exposed(self, sales_df):
        assert isinstance(ChartAdvisor(sales_df).profile, DataProfile)
