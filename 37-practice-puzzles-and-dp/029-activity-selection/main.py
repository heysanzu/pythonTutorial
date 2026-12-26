def select(activities):
    chosen, last_end = [], -1
    for start, end in sorted(activities, key=lambda a: a[1]):
        if start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen

print(select([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]))
