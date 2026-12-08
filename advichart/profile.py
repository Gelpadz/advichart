"""Column and DataFrame profiling for AdviChart."""

from __future__ import annotations

import pandas as pd
from pandas.api import types as pdt


class ColumnInfo:
    """Immutable description of a single DataFrame column.

    Args:
        name: Column label in the source DataFrame.
        kind: One of ``"numeric"``, ``"categorical"`` or ``"datetime"``.
        missing: Number of missing values.
        unique: Number of distinct non-missing values.
    """

    KINDS = ("numeric", "categorical", "datetime")

    def __init__(self, name, kind: str, missing: int, unique: int) -> None:
        """Validate and store the column description."""
        if kind not in self.KINDS:
            raise ValueError(f"kind must be one of {self.KINDS}, got {kind!r}")
        if missing < 0 or unique < 0:
            raise ValueError("missing and unique must be non-negative")
        self._name = name
        self._kind = kind
        self._missing = int(missing)
        self._unique = int(unique)

    @property
    def name(self):
        """Column label."""
        return self._name

    @property
    def kind(self) -> str:
        """Column kind: numeric, categorical or datetime."""
        return self._kind

    @property
    def missing(self) -> int:
        """Count of missing values."""
        return self._missing

    @property
    def unique(self) -> int:
        """Count of distinct non-missing values."""
        return self._unique

    def is_numeric(self) -> bool:
        """Return True when the column holds numeric data."""
        return self._kind == "numeric"

    def _key(self) -> tuple:
        """Return the tuple used for equality and hashing."""
        return (self._name, self._kind, self._missing, self._unique)

    def __repr__(self) -> str:
        """Return an unambiguous text form of the column."""
        return (
            f"ColumnInfo(name={self._name!r}, kind={self._kind!r}, "
            f"missing={self._missing}, unique={self._unique})"
        )

    def __eq__(self, other: object) -> bool:
        """Return True when name, kind, missing and unique all match."""
        if not isinstance(other, ColumnInfo):
            return NotImplemented
        return self._key() == other._key()

    def __hash__(self) -> int:
        """Hash consistently with ``__eq__``."""
        return hash(self._key())


class DataProfile:
    """Profile of a DataFrame: one :class:`ColumnInfo` per column.

    Args:
        df: The DataFrame to profile. It must have at least one column.

    Raises:
        TypeError: If ``df`` is not a pandas DataFrame.
        ValueError: If ``df`` has no columns.
    """

    def __init__(self, df: pd.DataFrame) -> None:
        """Profile every column of ``df``."""
        if not isinstance(df, pd.DataFrame):
            raise TypeError("DataProfile expects a pandas DataFrame")
        if df.shape[1] == 0:
            raise ValueError("DataFrame must have at least one column")
        if not df.columns.is_unique:
            raise ValueError("DataFrame column names must be unique")
        self._df = df
        self._columns = [self._describe(df[name]) for name in df.columns]

    @staticmethod
    def _describe(series: pd.Series) -> ColumnInfo:
        """Classify one column and count its missing and unique values."""
        if pdt.is_bool_dtype(series):
            kind = "categorical"
        elif pdt.is_numeric_dtype(series):
            kind = "numeric"
        elif pdt.is_datetime64_any_dtype(series):
            kind = "datetime"
        else:
            kind = "categorical"
        return ColumnInfo(
            name=series.name,
            kind=kind,
            missing=int(series.isna().sum()),
            unique=int(series.nunique(dropna=True)),
        )

    @property
    def data(self) -> pd.DataFrame:
        """The profiled DataFrame."""
        return self._df

    @property
    def columns(self) -> list:
        """List of :class:`ColumnInfo`, in DataFrame order."""
        return list(self._columns)

    def columns_of_kind(self, kind: str) -> list:
        """Return the columns whose kind equals ``kind``."""
        return [c for c in self._columns if c.kind == kind]

    def summary(self) -> str:
        """Return a short, human-readable overview of the data."""
        lines = [f"{len(self._df)} rows x {len(self._columns)} columns"]
        for col in self._columns:
            lines.append(
                f"  - {col.name}: {col.kind}, "
                f"{col.unique} unique, {col.missing} missing"
            )
        return "\n".join(lines)

    def __len__(self) -> int:
        """Number of columns in the profile."""
        return len(self._columns)

    def __repr__(self) -> str:
        """Return the row and column counts."""
        return f"DataProfile(rows={len(self._df)}, columns={len(self._columns)})"
