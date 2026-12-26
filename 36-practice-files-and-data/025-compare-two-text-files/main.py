import difflib

old = ["apple\n", "banana\n", "cherry\n"]
new = ["apple\n", "blueberry\n", "cherry\n", "date\n"]
for line in difflib.unified_diff(old, new, "old.txt", "new.txt"):
    print(line, end="")
