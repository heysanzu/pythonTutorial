import pandas as pd

df = pd.DataFrame({"name": ["Ana", "Raj", "Ana", "Lee", "Raj"], "city": ["P", "D", "P", "M", "D"]})
print(df.duplicated().tolist())
print(df.drop_duplicates().shape, df["name"].nunique())
