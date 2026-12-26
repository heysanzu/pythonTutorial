# Leetspeak Converter

**Problem:** Replace letters with look-alike numbers: "elite" becomes "3l1t3".

**Idea:** `str.maketrans` builds a translation table that `translate` applies in one pass.
