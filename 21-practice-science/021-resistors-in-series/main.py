def resistors_in_series(r1, r2, r3):
    return r1 + r2 + r3

for r1, r2, r3 in [(10, 20, 30), (5, 5, 5), (100, 220, 470)]:
    print(f"r1={r1}, r2={r2}, r3={r3} -> {resistors_in_series(r1, r2, r3)}")
