from operator import attrgetter, itemgetter

people = [("ana", 30), ("raj", 22), ("lee", 27)]
print(sorted(people, key=itemgetter(1)))

class P:
    def __init__(self, n, a): self.n, self.a = n, a

print([p.n for p in sorted([P("x", 3), P("y", 1)], key=attrgetter("a"))])
