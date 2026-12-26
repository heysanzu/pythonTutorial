def schedule(jobs):
    jobs = sorted(jobs, key=lambda j: -j[2])
    slots = [None] * max(j[1] for j in jobs)
    for name, deadline, profit in jobs:
        for t in range(deadline - 1, -1, -1):
            if slots[t] is None:
                slots[t] = (name, profit)
                break
    return slots, sum(s[1] for s in slots if s)

print(schedule([("a", 2, 100), ("b", 1, 19), ("c", 2, 27), ("d", 1, 25), ("e", 3, 15)]))
