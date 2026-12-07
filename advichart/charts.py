    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high for a category plus a number, lower for a category alone."""
        names = BarChart.columns_for(profile)
        if not names:
            return 0.0
        base = 0.9 if len(names) == 2 else 0.55
        return round(base * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw category counts, or the mean of the numeric column per category."""
        kinds = ("categorical",) if len(self._columns) == 1 else ("categorical", "numeric")
        df = self._plot_rows(kinds)
        cat = self._columns[0]
        ax = self._new_axes()
        if len(self._columns) == 2:
            value = self._columns[1]
            series = df.groupby(cat, observed=True)[value].mean()
            ax.set_ylabel(f"Mean of {value}")
        else:
            series = df[cat].value_counts()
            ax.set_ylabel("Count")
        positions = range(len(series))
        ax.bar(positions, series.to_numpy(dtype=float))
        ax.set_xticks(list(positions), labels=[str(i) for i in series.index])
        ax.set_xlabel(str(cat))
        ax.tick_params(axis="x", rotation=30)
        self._finish(ax)


class LineChart(BaseChart):
    """Line chart of a numeric column over a datetime column."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first usable datetime/numeric pair."""
        dates = profile.columns_of_kind("datetime")
        nums = profile.columns_of_kind("numeric")
        for date, num in product(dates, nums):
            names = [date.name, num.name]
            if _quality(profile, names) > 0:
                return names
        return []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high when a datetime and a numeric column both exist."""
        names = LineChart.columns_for(profile)
        if not names:
            return 0.0
        return round(0.95 * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw the numeric column over time, sorted by date."""
        df = self._plot_rows(("datetime", "numeric"))
        x, y = self._columns
        df = df.sort_values(x)
        ax = self._new_axes()
        ax.plot(df[x], df[y].to_numpy(dtype=float), marker="o")
        ax.set_xlabel(str(x))
        ax.set_ylabel(str(y))
        ax.tick_params(axis="x", rotation=30)
        self._finish(ax)


class ScatterChart(BaseChart):
    """Scatter plot of two numeric columns."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first numeric pair with usable rows."""
        nums = profile.columns_of_kind("numeric")
        for left, right in combinations(nums, 2):
            names = [left.name, right.name]
            if _quality(profile, names) > 0:
                return names
        return []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score high when at least two numeric columns exist."""
        names = ScatterChart.columns_for(profile)
        if not names:
            return 0.0
        return round(0.85 * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw one point per row, ignoring rows with gaps."""
        df = self._plot_rows(("numeric", "numeric"))
        x, y = self._columns
        ax = self._new_axes()
        ax.scatter(df[x].to_numpy(dtype=float), df[y].to_numpy(dtype=float), alpha=0.7)
        ax.set_xlabel(str(x))
        ax.set_ylabel(str(y))
        self._finish(ax)


class HistogramChart(BaseChart):
    """Histogram showing the distribution of one numeric column."""

    @staticmethod
    def columns_for(profile: DataProfile) -> list:
        """Pick the first numeric column with usable rows."""
        nums = profile.columns_of_kind("numeric")
        for num in nums:
            if _quality(profile, [num.name]) > 0:
                return [num.name]
        return []

    @staticmethod
    def score(profile: DataProfile) -> float:
        """Score higher when it is the only numeric column."""
        names = HistogramChart.columns_for(profile)
        if not names:
            return 0.0
        only_one = len(profile.columns_of_kind("numeric")) == 1
        base = 0.7 if only_one else 0.5
        return round(base * _quality(profile, names), 4)

    def draw(self) -> None:
        """Draw the distribution of the numeric column."""
        df = self._plot_rows(("numeric",))
        col = self._columns[0]
        values = df[col].to_numpy(dtype=float)
        ax = self._new_axes()
        ax.hist(values, bins="auto", edgecolor="white")
        ax.set_xlabel(str(col))
        ax.set_ylabel("Frequency")

