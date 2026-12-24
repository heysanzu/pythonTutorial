def bytes_to_kilobytes(bytes_count):
    return bytes_count / 1024

for bytes_count in [1024, 5000, 1048576]:
    print(f"bytes_count={bytes_count} -> {bytes_to_kilobytes(bytes_count):.2f}")
