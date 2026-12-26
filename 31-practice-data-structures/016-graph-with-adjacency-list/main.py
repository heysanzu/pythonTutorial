from collections import defaultdict

graph = defaultdict(list)
for a, b in (("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")):
    graph[a].append(b)
    graph[b].append(a)
for node in sorted(graph):
    print(node, "->", graph[node])
