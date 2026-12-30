import pandas as pd

df = pd.DataFrame({"dept": ["IT", "HR", "IT", "HR", "IT"], "salary": [50, 42, 61, 45, 55]})
print(df.groupby("dept")["salary"].agg(["count", "mean", "max"]))
