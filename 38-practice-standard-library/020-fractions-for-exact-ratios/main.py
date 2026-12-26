from fractions import Fraction

a, b = Fraction(1, 3), Fraction(1, 6)
print(a + b, a * b, a / b, float(a))
print(Fraction("0.75"), Fraction(0.5), Fraction(22, 7).limit_denominator(10))
