import pandas as pd

df = pd.DataFrame({"name": ["Ana", "Raj", "Lee", "Mia"], "age": [21, 25, 23, 22], "city": ["Patna", "Delhi", "Patna", "Mumbai"]})
print(df)
print(df.shape, list(df.columns))
print(df.dtypes.to_dict())
