import numpy as np
import pandas as pd

df = pd.DataFrame({
    "city": ["Patna", "patna ", "Delhi", "Delhi", None, "Mumbai", "Mumbai"],
    "price": ["250", "250", "310", "310", "275", "9999", "290"],
    "rooms": [2, 2, 3, 3, 2, 4, np.nan],
})

print(df.isna().sum())

df["city"] = df["city"].str.strip().str.title()
df["price"] = pd.to_numeric(df["price"])
df = df.drop_duplicates()
df["rooms"] = df["rooms"].fillna(df["rooms"].median())
df = df.dropna(subset=["city"])

q1, q3 = df["price"].quantile([0.25, 0.75])
iqr = q3 - q1
clean = df[df["price"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)]

print(clean)
print(clean.groupby("city")["price"].mean())
print(clean[["price", "rooms"]].corr().round(2))
