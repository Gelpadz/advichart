# AdviChart

AdviChart is a chart advisor for pandas. Give it a DataFrame and it profiles
the columns, ranks the best chart types, explains why, and can draw the top
choice in one call.

Built for the OOP Final Project (Data Science, DS2).

## Installation

```bash
pip install advichart
```

Requires Python 3.9 or newer. pandas and matplotlib are installed automatically.

## Quick start

```python
import pandas as pd
from advichart import ChartAdvisor

df = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=6, freq="MS"),
    "region": ["N", "S", "E", "W", "N", "S"],
    "sales": [10, 12, 9, 14, 11, 13],
})

advisor = ChartAdvisor(df)
print(advisor.explain())           # ranked suggestions with reasons
recs = advisor.recommend(top_n=2)  # list of Recommendation objects
chart = advisor.auto_plot()        # draws the best chart
chart.save("best_chart.png")
```

Example output of `explain()`:

```
Chart ideas for DataProfile(rows=6, columns=3):
1. line (0.95) - Line chart fits datetime 'date', numeric 'sales'.
2. bar (0.90) - Bar chart fits categorical 'region', numeric 'sales'.
3. histogram (0.70) - Histogram chart fits numeric 'sales'.
```

## One-line helper functions

| Function | What it does |
|---|---|
| `quick_advice(df)` | Returns the ranked suggestions as text |
| `plot_best(df, path=None)` | Draws the best chart and optionally saves it |
| `profile_table(df)` | Returns a DataFrame describing every column |
| `missing_columns(df, threshold=0.0)` | Lists columns with missing values above a share |

## Classes

| Class | Role |
|---|---|
| `ColumnInfo` | Name, kind, missing and unique counts for one column |
| `DataProfile` | Profiles a DataFrame (composed of `ColumnInfo` objects) |
| `Recommendation` | A ranked suggestion; sortable by score |
| `ChartAdvisor` | Owns a `DataProfile`, ranks charts, builds the best one |
| `BaseChart` (abstract) | Interface: `draw()`, `score()`, `columns_for()`, `save()`, `show()` |
| `BarChart`, `LineChart`, `ScatterChart`, `HistogramChart` | Concrete charts |

OOP concepts used: encapsulation (private attributes with properties),
inheritance (four charts extend `BaseChart`), polymorphism (each chart overrides
`draw`, `score` and `columns_for`), dunder methods (`__repr__`, `__eq__`,
`__hash__`, `__lt__`, `__len__`) and composition (`ChartAdvisor` owns a
`DataProfile`, which contains `ColumnInfo` objects).

## Add your own chart

Subclass `BaseChart`, write `draw()`, `columns_for()` and `score()`, then register it:

```python
advisor.register_chart(MyChart)
```

`demo.py` shows a complete `PieChart` example.

## Project structure

```
advichart/
├── advichart/
│   ├── __init__.py
│   ├── profile.py          # ColumnInfo, DataProfile
│   ├── recommendation.py   # Recommendation
│   ├── charts.py           # BaseChart and the four chart classes
│   ├── advisor.py          # ChartAdvisor
│   └── utils.py            # one-line helper functions
├── tests/
├── demo.py
├── setup.py
├── requirements.txt
├── LICENSE
└── README.md
```

## Running the demo and tests

```bash
python demo.py            # prints the ranking and saves advichart_demo.png
pip install pytest
python -m pytest          # 40 tests
```

## Contributors

## Contributors

**DS2C-G8**

- ANAY, Raphy B.
- OBEDENCIO, Kearby D.
- OMANDAM, Athena Andrea
- PADERAN, Angelo T. (leader)
- RANCES, Dolly B.

## License

MIT. See the `LICENSE` file.
