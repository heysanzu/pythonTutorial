import math

def radius_of_a_sphere_from_volume(volume):
    return (3 * volume / (4 * math.pi)) ** (1 / 3)

for volume in [4.18879, 113.097, 523.599]:
    print(f"volume={volume} -> {radius_of_a_sphere_from_volume(volume):.2f}")
