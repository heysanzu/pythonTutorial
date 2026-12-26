data = [3, 7, 8, 12, 13, 14, 15, 18, 21, 22, 22, 25, 29, 30, 31, 38]
low, width = 0, 10
bins = {}
for x in data:
    bins[(x - low) // width] = bins.get((x - low) // width, 0) + 1
for b in sorted(bins):
    print(f"{b * width:>2}-{b * width + width - 1:<2} {'#' * bins[b]} {bins[b]}")
