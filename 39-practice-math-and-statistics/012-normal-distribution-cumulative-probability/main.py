import math

def cdf(x, mean=0, sd=1):
    return 0.5 * (1 + math.erf((x - mean) / (sd * math.sqrt(2))))

print(round(cdf(0), 4), round(cdf(1) - cdf(-1), 4), round(cdf(2) - cdf(-2), 4), round(cdf(3) - cdf(-3), 4))
