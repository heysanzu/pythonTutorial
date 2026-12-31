import pandas as pd

s = pd.Series(["red", "blue", "red", "green", "red", "blue"])
print(s.value_counts().to_dict())
print(s.value_counts(normalize=True).round(2).to_dict())
