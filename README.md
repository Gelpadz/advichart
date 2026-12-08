# AdviChart

AdviChart is a Python library for pandas that helps users identify suitable visualizations for their data. It analyzes a DataFrame, profiles its columns, ranks appropriate chart types, and explains the reasons behind its recommendations. It can also automatically generate the highest-ranked chart.

Developed by **DS2C-G8** as an Object-Oriented Programming Final Project for Data Science.

## Features

- **Data Profiling:** Examines DataFrame columns, including their data types, missing values, and unique values.
- **Chart Recommendations:** Ranks suitable chart types based on the characteristics of the dataset.
- **Recommendation Explanations:** Provides reasons why a particular chart is appropriate for the data.
- **Automatic Chart Generation:** Creates the highest-ranked visualization using a single method call.
- **Multiple Chart Types:** Supports bar charts, line charts, scatter plots, and histograms.

## Installation

AdviChart requires Python 3.9 or newer.

Install the project dependencies:

```bash
pip install pandas matplotlib
```

Clone the repository and install the package:

```bash
git clone -b before-utils https://github.com/Gelpadz/advichart.git
cd advichart
pip install .
```

## Quick Start

```python
import pandas as pd
from advichart import ChartAdvisor

# Create a sample DataFrame
df = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=6, freq="MS"),
    "region": ["N", "S", "E", "W", "N", "S"],
    "sales": [10, 12, 9, 14, 11, 13],
})

# Initialize the chart advisor
advisor = ChartAdvisor(df)

# Display chart recommendations with explanations
print(advisor.explain())

# Get the top two recommendations
recommendations = advisor.recommend(top_n=2)

# Generate the highest-ranked chart
chart = advisor.auto_plot()

# Save the chart
chart.save("best_chart.png")
```

## Main Classes

| Class | Description |
|---|---|
| `ColumnInfo` | Stores information about an individual DataFrame column. |
| `DataProfile` | Analyzes a DataFrame and organizes information about its columns. |
| `Recommendation` | Represents a chart recommendation, including its type, columns, score, and explanation. |
| `ChartAdvisor` | Coordinates data profiling, chart recommendations, and automatic chart generation. |
| `BaseChart` | Abstract parent class that defines the common chart interface. |
| `BarChart` | Creates bar charts for categorical and numerical data. |
| `LineChart` | Creates line charts for ordered or time-based data. |
| `ScatterChart` | Creates scatter plots to show relationships between numerical variables. |
| `HistogramChart` | Displays the distribution of numerical data. |

## Object-Oriented Programming Concepts

AdviChart applies the following OOP concepts:

- **Encapsulation:** Uses private attributes and properties to manage access to internal data.
- **Inheritance:** The concrete chart classes inherit from the abstract `BaseChart` class.
- **Polymorphism:** Chart classes implement their own versions of chart-related methods.
- **Composition:** `ChartAdvisor` uses a `DataProfile`, which contains `ColumnInfo` objects.
- **Dunder Methods:** Special methods support object representation, comparison, sorting, and other operations.

## Project Structure

```text
advichart/
├── UML_Diagram/
│   └── class_diagram.md
├── advichart/
│   ├── __init__.py
│   ├── advisor.py
│   ├── charts.py
│   ├── profile.py
│   └── recommendation.py
├── tests/
│   ├── conftest.py
│   └── test_advichart.py
├── .gitignore
├── LICENSE
├── README.md
├── demo.py
├── pyproject.toml
└── setup.py
```

## Running the Demo

Run the demonstration script from the project directory:

```bash
python demo.py
```

The demo showcases AdviChart's profiling and recommendation features using sample datasets. It also generates visualizations:

- `demo_sales.png`
- `demo_scores.png`
- `demo_heights.png`

## Running the Tests

Install pytest:

```bash
pip install pytest
```

Run the test suite:

```bash
python -m pytest -v
```

The current test suite contains **51 passing tests**.

## Contributors

**DS2C-G8**

- ANAY, Raphy B.
- OBEDENCIO, Kearby D.
- OMANDAM, Athena Andrea
- PADERAN, Angelo T. (Leader)
- RANCES, Dolly B.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
