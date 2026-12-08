
# --- Recommendation ----------------------------------------------------
def test_recommendation_ordering_and_validation():
    low = Recommendation("a", ["x"], 0.2, "r")
    high = Recommendation("b", ["x"], 0.9, "r")
    assert low < high
    assert sorted([high, low])[0] is low
    with pytest.raises(ValueError):
        Recommendation("c", ["x"], 1.5, "r")


# --- BaseChart ---------------------------------------------------------
def test_base_chart_is_abstract(df):
    with pytest.raises(TypeError):
        BaseChart(df, ["sales"])


def test_chart_validates_columns(df):
    with pytest.raises(ValueError):
        BarChart(df, ["nope"])
    with pytest.raises(ValueError):
        BarChart(df, [])


@pytest.mark.parametrize(
    "chart_class,columns",
    [
        (BarChart, ["region", "sales"]),
        (BarChart, ["region"]),
        (LineChart, ["date", "sales"]),
        (ScatterChart, ["sales", "units"]),
        (HistogramChart, ["units"]),
    ],
)
def test_every_chart_draws_and_saves(df, tmp_path, chart_class, columns):
    chart = chart_class(df, columns, title="T")
    assert chart.title == "T"
    out = tmp_path / "chart.png"
    chart.save(str(out))
    assert out.exists() and out.stat().st_size > 0
    assert chart_class.__name__ in repr(chart)


# --- Scores ------------------------------------------------------------
def test_scores_polymorphic_and_bounded(df):
    p = DataProfile(df)
    for cls in (BarChart, LineChart, ScatterChart, HistogramChart):
        assert 0 < cls.score(p) <= 1


def test_missing_data_lowers_score():
    clean = pd.DataFrame({"a": [1, 2, 3, 4], "b": [4, 3, 2, 1]})
    gappy = pd.DataFrame({"a": [1, None, None, 4], "b": [4, 3, 2, 1]})
    assert ScatterChart.score(DataProfile(gappy)) < ScatterChart.score(DataProfile(clean))


# --- ChartAdvisor ------------------------------------------------------
def test_recommend_ranks_best_first(df):
    recs = ChartAdvisor(df).recommend(top_n=4)
    assert recs[0].chart_type == "line"
    assert [r.score for r in recs] == sorted((r.score for r in recs), reverse=True)
    assert len(ChartAdvisor(df).recommend(top_n=2)) == 2


def test_recommend_validates_top_n(df):
    with pytest.raises(ValueError):
        ChartAdvisor(df).recommend(top_n=0)


def test_explain_lists_ranking(df):
    text = ChartAdvisor(df).explain()
    assert "1. line" in text


def test_auto_plot_returns_drawn_chart(df):
    chart = ChartAdvisor(df).auto_plot()
    assert isinstance(chart, LineChart)
    assert chart._figure is not None


def test_single_numeric_column_gets_histogram():
    advisor = ChartAdvisor(pd.DataFrame({"v": [1, 2, 3, 4, 5]}))
    assert advisor.recommend(1)[0].chart_type == "histogram"


def test_no_suitable_chart():
    advisor = ChartAdvisor(pd.DataFrame({"d": pd.date_range("2026-01-01", periods=3)}))
    assert advisor.recommend() == []
    assert "No suitable" in advisor.explain()
    with pytest.raises(ValueError):
        advisor.auto_plot()


def test_register_chart(df):
    class PieChart(BaseChart):
        @staticmethod
        def columns_for(profile):
            return ["region", "sales"]

        @staticmethod
        def score(profile):
            return 0.99

        def draw(self):
            self._new_axes()

    advisor = ChartAdvisor(df)
    advisor.register_chart(PieChart)
    advisor.register_chart(PieChart)  # duplicate ignored
    assert advisor.recommend(1)[0].chart_type == "pie"
    with pytest.raises(TypeError):
        advisor.register_chart(int)
    with pytest.raises(TypeError):
        advisor.register_chart(BaseChart)
