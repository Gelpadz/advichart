"""Demo: let AdviChart pick a chart for a small sales table."""

import matplotlib

matplotlib.use("Agg")  # draw to files; remove this line to open windows

import pandas as pd

from advichart import (
    BaseChart,
    ChartAdvisor,
    DataProfile,
    missing_columns,
    profile_table,
)


class PieChart(BaseChart):
    """Custom chart: share of a numeric total per category (shows polymorphism)."""

    @staticmethod
    def columns_for(profile):
        """Select a category and finite, nonnegative values with a positive total."""
        cats = [c for c in profile.columns_of_kind("categorical") if 2 <= c.unique <= 6]
        nums = profile.columns_of_kind("numeric")
        for cat in cats:
            for num in nums:
                df = profile.data[[cat.name, num.name]].dropna()
                values = df[num.name]
                if (not df.empty and not values.isin([float("inf"), float("-inf")]).any()
                        and (values >= 0).all() and 0 < values.sum() < float("inf")):
                    return [cat.name, num.name]
        return []

    @staticmethod
    def score(profile):
        """Return 0.8 for suitable pie data and zero otherwise."""
        return 0.8 if PieChart.columns_for(profile) else 0.0

    def draw(self):
        """Draw the share of the total for each category."""
        df = self._plot_rows(("categorical", "numeric"))
        cat, value = self._columns
        totals = df.groupby(cat, observed=True)[value].sum()
        if (df[value] < 0).any() or not 0 < totals.sum() < float("inf"):
            raise ValueError("Pie charts require nonnegative values and a positive finite total")
        ax = self._new_axes()
        ax.pie(totals.to_numpy(dtype=float), labels=[str(i) for i in totals.index], autopct="%1.0f%%")
        self._finish(ax)


def main():
    """Run the sales example, register a custom chart, and save the winner."""
    df = pd.DataFrame(
        {
            "date": pd.date_range("2026-01-01", periods=8, freq="MS"),
            "region": ["North", "South", "East", "West"] * 2,
            "sales": [120, 95, 140, 110, 150, 100, 160, 125],
            "units": [12, 9, 15, 11, 16, 10, 17, 13],
        }
    )

    print(DataProfile(df).summary())
    print()
    print(profile_table(df))
    print("Columns with gaps:", missing_columns(df))
    print()

    advisor = ChartAdvisor(df)
    print(advisor.explain())

    advisor.register_chart(PieChart)
    print()
    print("After registering PieChart:")
    for rec in advisor.recommend(top_n=5):
        print(" ", rec)

    chart = advisor.auto_plot()
    chart.save("advichart_demo.png")
    print(f"\nSaved {chart!r} to advichart_demo.png")


if __name__ == "__main__":
    main()
