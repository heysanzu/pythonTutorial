import pandas as pd

s = pd.Series(["  Ana Smith ", "RAJ kumar", "lee Wong"])
print(s.str.strip().str.title().tolist())
print(s.str.strip().str.split(" ", expand=True))
print(s.str.contains("an", case=False).tolist())
