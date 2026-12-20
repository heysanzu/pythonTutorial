# Pandas

Tables of data with labeled rows and columns.

```
pip install pandas
```

- `Series` is one column, `DataFrame` is a table.
- Read data: `pd.read_csv`, `pd.read_excel`, `pd.read_json`.
- Select: `df["col"]`, `df.loc[...]`, `df.iloc[...]`.
- Clean: `dropna`, `fillna`, `drop_duplicates`, `astype`.
- Analyse: `groupby`, `merge`, `pivot_table`, `describe`.
