"""Demonstration of AdviChart.

Run from the project folder:  python demo.py
It asks AdviChart which chart suits three different tables,
saves the winning chart of each as a PNG file, and prints the results.
"""

import matplotlib

matplotlib.use("Agg")  # save pictures without opening a window

import pandas as pd

from advichart import ChartAdvisor


def show(title, df, filename):
    """Print the advisor's ranking for `df` and save the top chart."""
    print(f"=== {title} ===")
    advisor = ChartAdvisor(df)
    print(advisor.profile.summary())
    print(advisor.explain())
    chart = advisor.auto_plot()
    chart.save(filename)
    print(f"Saved {filename} ({type(chart).__name__})\n")


# 1. Sales over time and by region: a line chart should win.
sales = pd.DataFrame({
    "month": pd.to_datetime(["2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01"]),
    "region": ["North", "South", "North", "South"],
    "sales": [120, 150, 170, 210],
    "cost": [80, 90, 100, 130],
})
show("Monthly sales", sales, "demo_sales.png")

# 2. Student scores by section: a bar chart should win.
scores = pd.DataFrame({
    "section": ["DS2A", "DS2B", "DS2C", "DS2A", "DS2B", "DS2C"],
    "score": [88, 92, 79, 85, 90, 83],
})
show("Scores by section", scores, "demo_scores.png")

# 3. One column of numbers with a gap: a histogram should win.
heights = pd.DataFrame({"height_cm": [150, 152, 155, 158, 160, 161, 163, 165, 170, None]})
show("Heights (one value missing)", heights, "demo_heights.png")

print("Done. Open the three PNG files to see the charts.")
