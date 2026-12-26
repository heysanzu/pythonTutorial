def hms(seconds):
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

for s in (59, 3600, 3661, 86399, 100000):
    print(s, hms(s))
