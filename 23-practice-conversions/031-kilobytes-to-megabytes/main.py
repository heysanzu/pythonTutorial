def kilobytes_to_megabytes(kb):
    return kb / 1024

for kb in [1024, 5000, 2048]:
    print(f"kb={kb} -> {kilobytes_to_megabytes(kb):.2f}")
