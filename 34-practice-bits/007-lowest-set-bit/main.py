for n in (12, 40, 7, 64, 96):
    print(f"{n:>3} = {n:08b}  lowest set bit: {n & -n:>3}")
