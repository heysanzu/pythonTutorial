import math

def escape_velocity(mass, radius):
    return math.sqrt(2 * 6.674e-11 * mass / radius)

for mass, radius in [(5.97e+24, 6370000.0), (7.35e+22, 1740000.0), (1.99e+30, 696000000.0)]:
    print(f"mass={mass}, radius={radius} -> {escape_velocity(mass, radius):.2f}")
