"""The Recommendation value object returned by ChartAdvisor."""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:  # pragma: no cover
    from .charts import BaseChart


class Recommendation:
    """One ranked chart suggestion.

    Recommendations order by ``score`` so ``sorted(recs)`` ranks them from
    weakest to strongest.

    Args:
        chart_type: Short chart name, e.g. ``"bar"``.
        columns: Names of the DataFrame columns the chart would use.
        score: Suitability between 0 and 1 (higher is better).
        reason: Plain-language explanation of the suggestion.
        chart_class: The :class:`BaseChart` subclass that can draw it.
    """

    def __init__(
        self,
        chart_type: str,
        columns: list,
        score: float,
        reason: str,
        chart_class: Optional[type["BaseChart"]] = None,
    ) -> None:
        """Validate and store the recommendation."""
        if not 0.0 <= score <= 1.0:
            raise ValueError("score must be between 0 and 1")
        self._chart_type = chart_type
        self._columns = list(columns)
        self._score = float(score)
        self._reason = reason
        self._chart_class = chart_class

    @property
    def chart_type(self) -> str:
        """Short chart name."""
        return self._chart_type

    @property
    def columns(self) -> list:
        """Column names the chart would use."""
        return list(self._columns)

    @property
    def score(self) -> float:
        """Suitability score in [0, 1]."""
        return self._score

    @property
    def reason(self) -> str:
        """Why this chart was suggested."""
        return self._reason

    @property
    def chart_class(self) -> Optional[type["BaseChart"]]:
        """The chart class this recommendation points to."""
        return self._chart_class

    def __lt__(self, other: object) -> bool:
        """Order recommendations by score."""
        if not isinstance(other, Recommendation):
            return NotImplemented
        return self._score < other._score

    def __eq__(self, other: object) -> bool:
        """Return True when chart type, columns and score match."""
        if not isinstance(other, Recommendation):
            return NotImplemented
        return (self._chart_type, self._columns, self._score) == (
            other._chart_type,
            other._columns,
            other._score,
        )

    def __hash__(self) -> int:
        """Hash consistently with ``__eq__``."""
        return hash((self._chart_type, tuple(self._columns), self._score))

    def __repr__(self) -> str:
        """Return an unambiguous text form of the recommendation."""
        return (
            f"Recommendation(chart_type={self._chart_type!r}, "
            f"columns={self._columns!r}, score={self._score:.2f})"
        )
