import numpy as np
import pandas as pd

df = pd.DataFrame({"a": [1, np.nan, 3, 4], "b": ["x", "y", None, "w"]})
print(df.isna().sum().to_dict())
print(df.fillna({"a": df["a"].mean(), "b": "unknown"}))
print(df.dropna().shape)
