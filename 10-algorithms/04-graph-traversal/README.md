# Graph Traversal: BFS and DFS

A graph is nodes connected by edges, stored as a dictionary of neighbour lists.

- **BFS** (breadth first) uses a queue and visits nearest nodes first. It finds the shortest path when every edge costs the same.
- **DFS** (depth first) uses a stack or recursion and goes as deep as possible first.
- Keep a `visited` set to avoid loops.
