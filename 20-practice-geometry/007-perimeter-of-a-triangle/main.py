def perimeter_of_a_triangle(a, b, c):
    return a + b + c

for a, b, c in [(3, 4, 5), (6, 6, 6), (7, 8, 9)]:
    print(f"a={a}, b={b}, c={c} -> {perimeter_of_a_triangle(a, b, c)}")
