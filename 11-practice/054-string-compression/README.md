# String Compression

**Problem:** Compress repeated characters: "aaabbbcc" becomes "a3b3c2".

**Idea:** `itertools.groupby` groups consecutive equal characters.
