import pandas as pd

ages = pd.Series([5, 17, 25, 42, 67, 80])
groups = pd.cut(ages, bins=[0, 12, 19, 64, 120], labels=["child", "teen", "adult", "senior"])
print(groups.tolist())
print(groups.value_counts().to_dict())
