# AdviChart

**A Python chart advisor library for pandas DataFrames.**

AdviChart is a Python library that analyzes pandas DataFrames, recommends suitable chart types, ranks them based on data suitability, and automatically generates the best chart.

## Project Overview

Choosing the right chart for a dataset can be challenging, especially when working with different types of data. AdviChart helps simplify this process by profiling DataFrame columns and recommending appropriate visualizations.

It uses object-oriented programming principles to organize its chart classes and recommendation system.

## Features

- **Data Profiling** – Analyzes DataFrame columns and identifies numeric, categorical, and datetime data.
- **Chart Recommendations** – Suggests suitable chart types based on the dataset.
- **Chart Ranking** – Ranks recommendations using suitability scores.
- **Automatic Visualization** – Generates the highest-ranked chart with one method call.
- **Custom Chart Registration** – Allows users to register additional chart classes.

## Supported Chart Types

| Chart Type | Description |
|---|---|
| Bar Chart | Displays category counts or average values per category. |
| Line Chart | Shows numeric values over time. |
| Scatter Chart | Displays the relationship between two numeric columns. |
| Histogram | Shows the distribution of numeric values. |

## Requirements

- Python
- pandas
- matplotlib

## Installation

Install the required dependencies:

```bash
pip install pandas matplotlib
```

To use AdviChart from a local copy of the repository, clone the repository and install it after the package setup files are added:

```bash
git clone https://github.com/Gelpadz/advichart.git
cd advichart
```

## Basic Usage

The following example demonstrates how AdviChart can be used with a pandas DataFrame.

```python
import pandas as pd
from advichart import ChartAdvisor

data = pd.DataFrame({
    "Category": ["A", "B", "C", "A", "B"],
    "Sales": [100, 200, 150, 120, 180]
})

advisor = ChartAdvisor(data)

# Display the dataset profile
print(advisor.profile.summary())

# Get chart recommendations
recommendations = advisor.recommend()

for recommendation in recommendations:
    print(recommendation)

# Display an explanation of the recommendations
print(advisor.explain())

# Generate the best recommended chart
chart = advisor.auto_plot()

# Display the chart
chart.show()
```

# Main Components

| Class | Description |
|---|---|
| `ChartAdvisor` | Manages data profiling, chart recommendations, and automatic plotting. |
| `DataProfile` | Analyzes the structure and characteristics of a DataFrame. |
| `ColumnInfo` | Stores information about individual DataFrame columns. |
| `Recommendation` | Represents a ranked chart recommendation. |
| `BaseChart` | Abstract parent class for chart implementations. |
| `BarChart` | Creates bar charts. |
| `LineChart` | Creates line charts. |
| `ScatterChart` | Creates scatter plots. |
| `HistogramChart` | Creates histograms. |

## Project Structure

```text
advichart/
│
├── UML_Diagram/
│
├── advichart/
│   ├── __init__.py
│   ├── advisor.py
│   ├── charts.py
│   ├── profile.py
│   └── recommendation.py
│
├── .gitignore
├── LICENSE
└── README.md
```

# Contributors

DS2C-G8

- ANAY, Raphy B.
- OBEDENCIO, Kearby D.
- OMANDAM, Athena Andrea
- PADERAN, Angelo T.
- RANCES, Dolly B.
# License

This project is licensed under the **MIT License**.

Copyright (c) 2026 Gelpadz.
