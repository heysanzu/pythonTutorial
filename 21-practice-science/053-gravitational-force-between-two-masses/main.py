G = 6.674e-11

def gravity(m1, m2, r):
    return G * m1 * m2 / r ** 2

for name, m1, m2, r in (("Earth and a 70 kg person", 5.97e24, 70, 6.37e6), ("Earth and Moon", 5.97e24, 7.35e22, 3.84e8), ("two 1000 kg cars, 10 m apart", 1000, 1000, 10)):
    print(f"{name}: {gravity(m1, m2, r):.3e} N")
