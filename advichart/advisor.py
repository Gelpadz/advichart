"""ChartAdvisor: profiles a DataFrame, ranks chart types and draws the best."""

from __future__ import annotations

import inspect
import math

import pandas as pd

from .charts import BarChart, BaseChart, HistogramChart, LineChart, ScatterChart
from .profile import DataProfile
from .recommendation import Recommendation


class ChartAdvisor:
    """Recommend (and optionally draw) the best chart for a DataFrame.

    The advisor owns a :class:`DataProfile` and a list of chart classes.
    Because every chart class shares the :class:`BaseChart` interface, new
    chart types can be added with :meth:`register_chart`.

    Args:
        data: The DataFrame to analyse.
    """

    def __init__(self, data: pd.DataFrame) -> None:
        """Profile ``data`` and register the built-in chart types."""
        self._profile = DataProfile(data)
        self._chart_classes = [BarChart, LineChart, ScatterChart, HistogramChart]

    @property
    def profile(self) -> DataProfile:
        """The profile of the analysed DataFrame."""
        return self._profile

    @staticmethod
    def _label(chart_class: type) -> str:
        """Return the short chart name, e.g. ``'bar'`` for BarChart."""
        name = chart_class.__name__
        return (name[: -len("Chart")] if name.endswith("Chart") else name).lower()

    def _reason(self, chart_class: type, names: list) -> str:
        """Return a one-sentence reason for suggesting ``chart_class``."""
        kinds = {c.name: c.kind for c in self._profile.columns}
        parts = ", ".join(f"{kinds[n]} '{n}'" for n in names)
        return f"{self._label(chart_class).capitalize()} chart fits {parts}."

    def recommend(self, top_n: int = 3) -> list:
        """Return up to ``top_n`` recommendations, best first.

        Charts that cannot represent the data (score 0) are left out.

        Raises:
            ValueError: If ``top_n`` is not a positive integer.
        """
        if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1:
            raise ValueError("top_n must be a positive integer")
        recs = []
        for chart_class in self._chart_classes:
            score = float(chart_class.score(self._profile))
            if not math.isfinite(score) or not 0.0 <= score <= 1.0:
                raise ValueError(f"{chart_class.__name__}.score() must return a finite value in [0, 1]")
            if score == 0:
                continue
            names = list(chart_class.columns_for(self._profile))
            if not names or len(set(names)) != len(names) or any(n not in self._profile.data.columns for n in names):
                raise ValueError(f"{chart_class.__name__}.columns_for() returned invalid columns")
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

    def explain(self) -> str:
        """Return a readable ranking of the recommended charts."""
        recs = self.recommend()
        if not recs:
            return "No suitable chart type was found for this data."
        lines = [f"Chart ideas for {self._profile!r}:"]
        for rank, rec in enumerate(recs, start=1):
            lines.append(f"{rank}. {rec.chart_type} ({rec.score:.2f}) - {rec.reason}")
        return "\n".join(lines)

    def auto_plot(self) -> BaseChart:
        """Build and draw the top-ranked chart, then return it.

        Raises:
            ValueError: If no chart type fits the data.
        """
        recs = self.recommend(top_n=1)
        if not recs:
            raise ValueError("No suitable chart type was found for this data.")
        best = recs[0]
        chart = best.chart_class(self._profile.data, best.columns)
        chart.draw()
        return chart

    def register_chart(self, chart_class: type) -> None:
        """Add a custom :class:`BaseChart` subclass to the candidates.

        Raises:
            TypeError: If ``chart_class`` is not a concrete BaseChart subclass.
        """
        if not (inspect.isclass(chart_class) and issubclass(chart_class, BaseChart)):
            raise TypeError("chart_class must be a subclass of BaseChart")
        if inspect.isabstract(chart_class):
            raise TypeError("chart_class must implement all abstract methods")
        if chart_class not in self._chart_classes:
            self._chart_classes.append(chart_class)
