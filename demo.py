                if df.empty:
                    continue
                if values.isin([float("inf"), float("-inf")]).any():
                    continue
                if (values < 0).any():
                    continue
                if 0 < values.sum() < float("inf"):
                    return [cat.name, num.name]
        return []

    @staticmethod
    def score(profile):
        """Return 0.8 for suitable pie data and zero otherwise."""
        if PieChart.columns_for(profile):
            return 0.8
        return 0.0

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
