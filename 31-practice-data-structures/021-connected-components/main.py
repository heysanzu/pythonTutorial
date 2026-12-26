graph = {0: [1, 2], 1: [0], 2: [0], 3: [4], 4: [3], 5: []}
seen, count = set(), 0

def visit(n):
    if n in seen:
        return
    seen.add(n)
    for m in graph[n]:
        visit(m)

for node in graph:
    if node not in seen:
        count += 1
        visit(node)
print("components:", count)
