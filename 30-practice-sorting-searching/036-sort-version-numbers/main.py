versions = ["1.10.0", "1.2.0", "1.9.5", "1.2.10", "0.9"]
print(sorted(versions, key=lambda v: tuple(int(p) for p in v.split("."))))
