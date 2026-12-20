import pandas as pd

df = pd.DataFrame({
    "name": ["Ana", "Raj", "Lee", "Mia", "Sam"],
    "dept": ["IT", "HR", "IT", "HR", "IT"],
    "salary": [50000, 42000, 61000, None, 55000],
    "age": [28, 35, 31, 40, 26],
})

print(df.head())
print(df.describe())

df["salary"] = df["salary"].fillna(df["salary"].mean())
print(df[df["age"] > 30])

print(df.groupby("dept")["salary"].agg(["mean", "max"]))

df["grade"] = pd.cut(df["salary"], [0, 45000, 55000, 1e9], labels=["low", "mid", "high"])
print(df.sort_values("salary", ascending=False))
