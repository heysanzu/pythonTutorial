import time
from contextlib import contextmanager

class Stopwatch:
    def __init__(self):
        self.start_time = None
        self.laps = []

    def start(self):
        self.start_time = time.perf_counter()

    def lap(self):
        self.laps.append(time.perf_counter() - self.start_time)
        return self.laps[-1]

@contextmanager
def timed(label):
    start = time.perf_counter()
    yield
    print(f"{label}: {time.perf_counter() - start:.4f}s")

watch = Stopwatch()
watch.start()
sum(range(1_000_000))
print("lap 1 recorded:", watch.lap() > 0)

with timed("sorting 200000 numbers"):
    sorted(range(200000, 0, -1))
