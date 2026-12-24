def area_of_a_trapezium(parallel_a, parallel_b, height):
    return 0.5 * (parallel_a + parallel_b) * height

for parallel_a, parallel_b, height in [(6, 10, 4), (5, 7, 3), (12, 8, 5)]:
    print(f"parallel_a={parallel_a}, parallel_b={parallel_b}, height={height} -> {area_of_a_trapezium(parallel_a, parallel_b, height):.2f}")
