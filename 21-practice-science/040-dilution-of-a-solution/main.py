def dilution_of_a_solution(c1, v1, v2):
    return c1 * v1 / v2

for c1, v1, v2 in [(2, 100, 400), (5, 50, 250), (1, 10, 30)]:
    print(f"c1={c1}, v1={v1}, v2={v2} -> {dilution_of_a_solution(c1, v1, v2):.2f}")
