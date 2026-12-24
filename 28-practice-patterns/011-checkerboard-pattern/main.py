for r in range(8):
    print("".join("#" if (r + c) % 2 else "." for c in range(8)))
