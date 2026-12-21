# Viva: NumPy, Pandas and Matplotlib

**Q1. What is NumPy?**
A library for fast numerical work with multi-dimensional arrays.

**Q2. How is a NumPy array different from a list?**
It holds one data type, uses less memory and supports fast vectorised maths.

**Q3. How do you create an array?**
`np.array([1, 2, 3])`, `np.zeros(5)`, `np.arange(10)`, `np.linspace(0, 1, 5)`.

**Q4. What are `shape` and `dtype`?**
`shape` gives the dimensions. `dtype` gives the element type.

**Q5. What is Pandas?**
A library for working with tabular data using `Series` and `DataFrame`.

**Q6. How do you read a CSV file?**
`pd.read_csv("file.csv")`

**Q7. How do you see the first rows and a summary?**
`df.head()`, `df.info()`, `df.describe()`.

**Q8. How do you select a column and filter rows?**
`df["age"]` and `df[df["age"] > 18]`.

**Q9. What is `groupby`?**
Splits data into groups and applies a function such as `mean` to each.

**Q10. How do you handle missing values?**
`dropna()` removes them, `fillna(value)` fills them.

**Q11. What is Matplotlib?**
A library for drawing charts.

**Q12. Name the common chart types.**
Line (`plot`), bar (`bar`), scatter (`scatter`), histogram (`hist`), pie (`pie`).

**Q13. Why add a title and axis labels?**
So the reader understands what the chart shows.
