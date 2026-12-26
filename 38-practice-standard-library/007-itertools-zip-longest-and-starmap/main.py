from itertools import starmap, zip_longest

print(list(zip_longest([1, 2, 3], "ab", fillvalue="-")))
print(list(starmap(pow, [(2, 3), (3, 2), (10, 3)])))
