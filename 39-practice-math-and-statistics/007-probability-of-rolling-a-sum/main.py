from collections import Counter

ways = Counter(a + b for a in range(1, 7) for b in range(1, 7))
for total in range(2, 13):
    print(f"{total:>2} {ways[total]:>2}/36 {ways[total] / 36:.3f}")
