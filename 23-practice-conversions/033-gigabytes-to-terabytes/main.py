def gigabytes_to_terabytes(gb):
    return gb / 1024

for gb in [1024, 512, 2048]:
    print(f"gb={gb} -> {gigabytes_to_terabytes(gb):.2f}")
