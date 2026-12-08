        return list(self._columns)

    @property
    def score(self):
        """Suitability score in [0, 1]."""
        return self._score

    @property
    def reason(self):
        """Why this chart was suggested."""
        return self._reason

    @property
    def chart_class(self):
        """The chart class this recommendation points to."""
        return self._chart_class

    def __lt__(self, other):
        """Order recommendations by score."""
        if not isinstance(other, Recommendation):
            return NotImplemented
        return self._score < other._score

    def __eq__(self, other):
        """Return True when chart type, columns and score match."""
        if not isinstance(other, Recommendation):
            return NotImplemented
        return (self._chart_type, self._columns, self._score) == (
            other._chart_type,
            other._columns,
            other._score,
        )

    def __hash__(self):
        """Hash consistently with ``__eq__``."""
        return hash((self._chart_type, tuple(self._columns), self._score))

    def __repr__(self):
        """Return an unambiguous text form of the recommendation."""
        return (
            f"Recommendation(chart_type={self._chart_type!r}, "
            f"columns={self._columns!r}, score={self._score:.2f})"
        )

