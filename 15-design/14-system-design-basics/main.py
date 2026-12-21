import time
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)

def slow_database(user_id):
    time.sleep(0.05)
    return {"id": user_id, "name": f"user{user_id}"}

cache = LRUCache(2)
hits = misses = 0
for user_id in (1, 2, 1, 3, 1, 2):
    if cache.get(user_id) is None:
        misses += 1
        cache.put(user_id, slow_database(user_id))
    else:
        hits += 1
print("hits:", hits, "misses:", misses)
print("cached users:", list(cache.data))

servers = ["app-1", "app-2", "app-3"]
for request_number in range(7):
    print(f"request {request_number} -> {servers[request_number % len(servers)]}")
