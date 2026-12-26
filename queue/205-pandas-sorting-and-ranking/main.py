import pandas as pd

df = pd.DataFrame({"name": ["Ana", "Raj", "Lee", "Mia"], "marks": [88, 72, 95, 72]})
df["rank"] = df["marks"].rank(ascending=False, method="min").astype(int)
print(df.sort_values("marks", ascending=False))
