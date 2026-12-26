from collections import defaultdict

words = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot", "cranberry"]

groups = defaultdict(list)
for word in words:
    groups[word[0]].append(word)

for letter, items in sorted(groups.items()):
    print(letter, items)
