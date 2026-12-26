class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)

uf = UnionFind(8)
for a, b in ((0, 1), (2, 3), (1, 3), (5, 6)):
    uf.union(a, b)
print(uf.find(0) == uf.find(2), uf.find(0) == uf.find(5))
print("groups:", len({uf.find(i) for i in range(8)}))
