import math

def pdf(x, mean=0, sd=1):
    return math.exp(-((x - mean) ** 2) / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))

for x in (-3, -2, -1, 0, 1, 2, 3):
    print(f"{x:>2} {pdf(x):.4f} {'#' * round(pdf(x) * 100)}")
