import io
import pandas as pd

csv = "name,marks,city\nAna,88,Patna\nRaj,72,Delhi\nLee,95,Patna\n"
df = pd.read_csv(io.StringIO(csv))
print(df)
print(df.groupby("city")["marks"].mean().to_dict())
