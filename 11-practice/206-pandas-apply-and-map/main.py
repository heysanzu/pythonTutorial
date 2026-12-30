import pandas as pd

df = pd.DataFrame({"name": ["ana", "raj"], "marks": [88, 35]})
df["name"] = df["name"].str.title()
df["result"] = df["marks"].apply(lambda m: "pass" if m >= 40 else "fail")
df["grade"] = df["marks"].map(lambda m: "A" if m >= 80 else "C")
print(df)
