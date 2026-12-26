def countdown(total):
    out = []
    for left in range(total, -1, -1):
        m, s = divmod(left, 60)
        out.append(f"{m:02d}:{s:02d}")
    return out

print(countdown(5))
print(countdown(65)[:3], "...", countdown(65)[-3:])
