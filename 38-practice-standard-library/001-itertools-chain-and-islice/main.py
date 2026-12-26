from itertools import chain, count, islice

print(list(chain([1, 2], "ab", (3.5,))))
print(list(islice(count(10, 5), 6)))
print(list(islice("abcdefgh", 2, 7, 2)))
