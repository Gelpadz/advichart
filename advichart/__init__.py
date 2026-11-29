"""AdviChart: a chart advisor for pandas DataFrames."""

from .advisor import ChartAdvisor
from .charts import BarChart, BaseChart, HistogramChart, LineChart, ScatterChart
from .profile import ColumnInfo, DataProfile
from .recommendation import Recommendation

__version__ = "0.1.0"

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
    "__version__",
]
