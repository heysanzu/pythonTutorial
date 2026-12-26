from math import comb

n, p = 10, 0.5
for k in range(n + 1):
    prob = comb(n, k) * p ** k * (1 - p) ** (n - k)
    print(f"{k:>2} {prob:.4f} {'#' * round(prob * 100)}")
