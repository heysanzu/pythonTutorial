def two_resistors_in_parallel(r1, r2):
    return r1 * r2 / (r1 + r2)

for r1, r2 in [(10, 10), (6, 3), (100, 300)]:
    print(f"r1={r1}, r2={r2} -> {two_resistors_in_parallel(r1, r2):.2f}")
