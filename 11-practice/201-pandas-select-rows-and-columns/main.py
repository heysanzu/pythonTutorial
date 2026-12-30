import pandas as pd

df = pd.DataFrame({"name": ["Ana", "Raj", "Lee", "Mia"], "marks": [88, 72, 95, 60]}, index=list("abcd"))
print(df.loc["b", "marks"], df.iloc[2, 0])
print(df[df["marks"] > 70])
print(df.loc[["a", "d"], ["name"]])
