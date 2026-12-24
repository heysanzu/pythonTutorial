def bar_to_psi(bar):
    return bar * 14.5038

for bar in [1, 2.2, 7]:
    print(f"bar={bar} -> {bar_to_psi(bar):.2f}")
