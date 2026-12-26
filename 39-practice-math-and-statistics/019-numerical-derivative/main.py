import math

def derivative(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

print(round(derivative(lambda x: x ** 3, 2), 4), "(exact 12)")
print(round(derivative(math.sin, 0), 4), "(exact 1)")
