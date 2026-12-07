"""AdviChart: a chart advisor for pandas DataFrames."""

from .advisor import ChartAdvisor
from .charts import BarChart, BaseChart, HistogramChart, LineChart, ScatterChart
from .profile import ColumnInfo, DataProfile
from .recommendation import Recommendation
from .utils import missing_columns, plot_best, profile_table, quick_advice

__version__ = "0.2.0"

__all__ = [
    "ChartAdvisor",
    "BaseChart",
    "BarChart",
    "LineChart",
    "ScatterChart",
    "HistogramChart",
    "ColumnInfo",
    "DataProfile",
    "Recommendation",
    "profile_table",
    "quick_advice",
    "plot_best",
    "missing_columns",
    "__version__",
]
