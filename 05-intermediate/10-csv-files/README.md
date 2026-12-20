# CSV Files

CSV is the simplest format for tables. The `csv` module handles quotes and commas correctly.

- `csv.reader` and `csv.writer` work with lists.
- `csv.DictReader` and `csv.DictWriter` work with dictionaries, one per row.
- Always open with `newline=""`.
- For big analysis use pandas, for small jobs `csv` is enough.
