import asyncio
import threading
import time

def worker(name, delay):
    time.sleep(delay)
    print("thread done:", name)

threads = [threading.Thread(target=worker, args=(f"t{i}", 1)) for i in range(3)]
start = time.perf_counter()
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"threads: {time.perf_counter() - start:.1f}s")

async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} finished"

async def main():
    results = await asyncio.gather(fetch("a", 1), fetch("b", 1), fetch("c", 1))
    print(results)

start = time.perf_counter()
asyncio.run(main())
print(f"asyncio: {time.perf_counter() - start:.1f}s")
