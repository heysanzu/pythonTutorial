# Binary Search

Finds an item in a **sorted** list by repeatedly halving the search range.

- Linear search: up to n steps. Binary search: about log2(n) steps.
- 1,000,000 items need only about 20 comparisons.
- The list must be sorted first.
- Python's `bisect` module already does this.
