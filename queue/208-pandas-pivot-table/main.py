import pandas as pd

df = pd.DataFrame({"city": ["A", "A", "B", "B", "A"], "product": ["x", "y", "x", "y", "x"], "sales": [10, 20, 30, 40, 50]})
print(df.pivot_table(index="city", columns="product", values="sales", aggfunc="sum", fill_value=0))
