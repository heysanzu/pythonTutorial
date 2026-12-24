def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        new = [i]
        for j, cb in enumerate(b, start=1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (ca != cb)))
        row = new
    return row[-1]

for pair in (("kitten", "sitting"), ("flaw", "lawn"), ("python", "python")):
    print(pair, edit_distance(*pair))
