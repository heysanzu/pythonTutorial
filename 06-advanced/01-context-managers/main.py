import time
from contextlib import contextmanager

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        print(f"elapsed: {time.perf_counter() - self.start:.4f}s")
        return False

with Timer():
    sum(range(1_000_000))

@contextmanager
def opened(name):
    print("open", name)
    try:
        yield name
    finally:
        print("close", name)

with opened("database") as db:
    print("using", db)
