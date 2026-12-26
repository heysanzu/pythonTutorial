import pandas as pd

days = pd.date_range("2026-12-01", periods=14, freq="D")
sales = pd.Series(range(1, 15), index=days)
print(sales.resample("W").sum())
