def megabytes_to_gigabytes(mb):
    return mb / 1024

for mb in [1024, 4096, 700]:
    print(f"mb={mb} -> {megabytes_to_gigabytes(mb):.2f}")
