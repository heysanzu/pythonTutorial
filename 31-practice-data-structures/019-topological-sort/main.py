from collections import deque

deps = {"shirt": ["tie", "belt"], "tie": ["jacket"], "pants": ["shoes", "belt"], "belt": ["jacket"], "socks": ["shoes"], "shoes": [], "jacket": []}
indegree = {n: 0 for n in deps}
for n in deps:
    for m in deps[n]:
        indegree[m] += 1
queue = deque(sorted(n for n, d in indegree.items() if d == 0))
order = []
while queue:
    n = queue.popleft()
    order.append(n)
    for m in deps[n]:
        indegree[m] -= 1
        if indegree[m] == 0:
            queue.append(m)
print(order)
