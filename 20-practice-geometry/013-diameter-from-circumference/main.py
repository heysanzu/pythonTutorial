import math

def diameter_from_circumference(circumference):
    return circumference / math.pi

for circumference in [31.4159, 6.2832, 12.5664]:
    print(f"circumference={circumference} -> {diameter_from_circumference(circumference):.2f}")
