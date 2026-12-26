class HashTable:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]

    def put(self, key, value):
        bucket = self.buckets[hash(key) % len(self.buckets)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        for k, v in self.buckets[hash(key) % len(self.buckets)]:
            if k == key:
                return v

t = HashTable()
for k, v in ((1, "one"), (9, "nine"), (17, "seventeen"), (2, "two")):
    t.put(k, v)
print(t.get(9), t.get(17), t.get(5))
print([len(b) for b in t.buckets])
