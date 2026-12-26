# Convert CSV to JSON

**Problem:** Turn a CSV table into a JSON list of objects.

**Idea:** `csv.DictReader` yields one dictionary per row, which `json.dumps` can write directly.
