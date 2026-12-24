def boyles_law_final_pressure(p1, v1, v2):
    return p1 * v1 / v2

for p1, v1, v2 in [(100, 2, 1), (101.3, 5, 2.5), (50, 10, 4)]:
    print(f"p1={p1}, v1={v1}, v2={v2} -> {boyles_law_final_pressure(p1, v1, v2):.2f}")
