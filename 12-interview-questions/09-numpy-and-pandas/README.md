# NumPy and Pandas Interview Questions

### Q1. Why is NumPy faster than lists?
Arrays store one type in contiguous memory and operations run in compiled C code, so there is no Python loop overhead (vectorisation).

### Q2. What is broadcasting?
The rule that lets arrays of different shapes work together by stretching size 1 dimensions. Example: adding a row `(3,)` to a matrix `(2, 3)`.

### Q3. Difference between `reshape`, `flatten` and `ravel`?
`reshape` changes shape. `flatten` returns a flattened copy. `ravel` returns a flattened view when possible.

### Q4. View vs copy in NumPy?
Slicing gives a view (shares memory), fancy indexing gives a copy. Use `.copy()` when you need independence.

### Q5. What is a pandas Series and DataFrame?
A Series is one labelled column. A DataFrame is a table of Series sharing an index.

### Q6. `loc` vs `iloc`?
`loc` selects by label, `iloc` by integer position.

### Q7. How do you handle missing values?
`isna()`, `dropna()`, `fillna(value)` or an imputer in scikit-learn. Choose by how much is missing and why.

### Q8. How do you merge DataFrames?
`pd.merge(a, b, on="id", how="left")`. `how` can be `inner`, `left`, `right` or `outer`. `concat` stacks them.

### Q9. Explain `groupby`.
Split data into groups, apply a function, combine the results: `df.groupby("city")["sales"].sum()`.

### Q10. `apply` vs vectorised operations?
Vectorised operations (`df["a"] + df["b"]`) are much faster. Use `apply` only when no vectorised form exists.

### Q11. How do you detect outliers?
IQR rule (below Q1 - 1.5 IQR or above Q3 + 1.5 IQR), z-score, or box plots.

### Q12. What is `SettingWithCopyWarning`?
Pandas warns when you assign to something that may be a copy of a slice. Use `.loc[row, col] = value` on the original frame.
