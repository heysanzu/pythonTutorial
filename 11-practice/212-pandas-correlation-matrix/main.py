import pandas as pd

df = pd.DataFrame({"hours": [1, 2, 3, 4, 5, 6], "marks": [35, 45, 55, 62, 78, 88], "sleep": [8, 7, 7, 6, 6, 5]})
print(df.corr().round(2))
