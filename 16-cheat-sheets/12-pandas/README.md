# Pandas Cheat Sheet

Tables of data. Import it as `import pandas as pd`.

## Load and look
| Code | Meaning |
|------|---------|
| `pd.read_csv("file.csv")` | load a CSV |
| `pd.DataFrame({"a": [1, 2]})` | build from a dictionary |
| `df.head()`, `df.tail()` | first and last rows |
| `df.shape` | rows and columns |
| `df.info()` | types and missing values |
| `df.describe()` | summary statistics |
| `df.columns`, `df.dtypes` | column names and types |

## Select
| Code | Meaning |
|------|---------|
| `df["age"]` | one column |
| `df[["name", "age"]]` | several columns |
| `df.loc[0, "name"]` | by label |
| `df.iloc[0, 1]` | by position |
| `df[df["age"] > 30]` | filter rows |
| `df.query("age > 30 and city == 'Patna'")` | filter with text |

## Clean
| Code | Meaning |
|------|---------|
| `df.isna().sum()` | missing values per column |
| `df.dropna()` | drop rows with gaps |
| `df.fillna(0)` | fill gaps |
| `df.drop_duplicates()` | remove repeated rows |
| `df["age"].astype(int)` | change type |
| `df.rename(columns={"a": "b"})` | rename |
| `df["name"].str.strip().str.title()` | clean text |

## Summarise
```python
import pandas as pd

df = pd.DataFrame({
    "dept": ["IT", "HR", "IT", "HR"],
    "salary": [50, 42, 61, 45],
})

print(df.groupby("dept")["salary"].mean())
print(df.groupby("dept").agg(total=("salary", "sum"), people=("salary", "count")))
print(df.sort_values("salary", ascending=False))
df["bonus"] = df["salary"] * 0.1
print(df["dept"].value_counts())
```

## Combine
| Code | Meaning |
|------|---------|
| `pd.concat([a, b])` | stack tables |
| `pd.merge(a, b, on="id", how="left")` | join on a column |
| `df.pivot_table(index="a", columns="b", values="c")` | pivot |
| `df.to_csv("out.csv", index=False)` | save |
