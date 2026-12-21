def interest(p, r, t):
    return p * r * t / 100

def rate(p, t, si):
    return si * 100 / (p * t)

def principal(r, t, si):
    return si * 100 / (r * t)

def time(p, r, si):
    return si * 100 / (p * r)

si = interest(5000, 6, 3)
print(si)
print(rate(5000, 3, si), principal(6, 3, si), time(5000, 6, si))
