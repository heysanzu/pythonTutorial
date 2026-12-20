from collections import Counter, defaultdict, deque, namedtuple

words = "to be or not to be that is the question".split()
counts = Counter(words)
print(counts.most_common(2))

groups = defaultdict(list)
for word in words:
    groups[len(word)].append(word)
print(dict(groups))

queue = deque([1, 2, 3], maxlen=4)
queue.appendleft(0)
queue.append(4)
print(queue)
queue.rotate(1)
print(queue)

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y, p._asdict())
