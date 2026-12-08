"""ChartAdvisor: profiles a DataFrame, ranks chart types and draws the best."""

import inspect

from .charts import BarChart, BaseChart, HistogramChart, LineChart, ScatterChart
from .profile import DataProfile
from .recommendation import Recommendation


class ChartAdvisor:
    """Profile the data and recommend charts."""

    def __init__(self, data):
        """Profile ``data`` and register the built-in chart types."""
        self._profile = DataProfile(data)
        self._chart_classes = [BarChart, LineChart, ScatterChart, HistogramChart]

    @property
    def profile(self):
        """The profile of the analysed DataFrame."""
        return self._profile

    @staticmethod
    def _label(chart_class):
        """Return the short chart name, e.g. ``'bar'`` for BarChart."""
        name = chart_class.__name__
        if name.endswith("Chart"):
            name = name[:-5]
        return name.lower()

    def _reason(self, chart_class, names):
        """Return a one-sentence reason for suggesting ``chart_class``."""
        kinds = {}
        for col in self._profile.columns:
            kinds[col.name] = col.kind
        parts = []
        for name in names:
            parts.append(f"{kinds[name]} '{name}'")
        description = ", ".join(parts)
        return f"{self._label(chart_class).capitalize()} chart fits {description}."

    def recommend(self, top_n=3):
        """Return the best chart suggestions first."""
        if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1:
            raise ValueError("top_n must be a positive integer")
        recs = []
        for chart_class in self._chart_classes:
            score = float(chart_class.score(self._profile))
            if not 0.0 <= score <= 1.0:
                raise ValueError(f"{chart_class.__name__}.score() must return a finite value in [0, 1]")
            if score == 0:
                continue
            names = list(chart_class.columns_for(self._profile))
            if not names or len(set(names)) != len(names):
                raise ValueError("Chart returned invalid columns")
            for name in names:
                if name not in self._profile.data.columns:
                    raise ValueError("Chart returned invalid columns")
            recs.append(
                Recommendation(
                    chart_type=self._label(chart_class),
                    columns=names,
                    score=score,
                    reason=self._reason(chart_class, names),
                    chart_class=chart_class,
                )
            )
        recs.sort(reverse=True)  # uses Recommendation.__lt__
        return recs[:top_n]

    def explain(self):
        """Return a readable ranking of the recommended charts."""
        recs = self.recommend()
        if not recs:
            return "No suitable chart type was found for this data."
        lines = [f"Chart ideas for {self._profile!r}:"]
        for rank, rec in enumerate(recs, start=1):
            lines.append(f"{rank}. {rec.chart_type} ({rec.score:.2f}) - {rec.reason}")
        return "\n".join(lines)

    def auto_plot(self):
        """Draw and return the best chart."""
        recs = self.recommend(top_n=1)
        if not recs:
            raise ValueError("No suitable chart type was found for this data.")
        best = recs[0]
        chart = best.chart_class(self._profile.data, best.columns)
        chart.draw()
        return chart

    def register_chart(self, chart_class):
        """Add a new chart class to the advisor."""
        if not isinstance(chart_class, type):
            raise TypeError("chart_class must be a class")
        if not issubclass(chart_class, BaseChart):
            raise TypeError("chart_class must be a subclass of BaseChart")
        if inspect.isabstract(chart_class):
            raise TypeError("chart_class must implement all abstract methods")
        if chart_class not in self._chart_classes:
            self._chart_classes.append(chart_class)
