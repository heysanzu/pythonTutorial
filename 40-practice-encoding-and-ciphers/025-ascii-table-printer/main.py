for start in range(32, 127, 16):
    print(" ".join(f"{c:3d}:{chr(c)}" for c in range(start, min(start + 16, 127))))
