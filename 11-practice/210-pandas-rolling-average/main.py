import pandas as pd

s = pd.Series([10, 12, 13, 12, 15, 16, 20])
print(s.rolling(3).mean().round(2).tolist())
print(s.expanding().max().tolist())
