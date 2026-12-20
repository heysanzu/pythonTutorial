import time
from concurrent.futures import ProcessPoolExecutor

def count_primes(limit):
    total = 0
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            total += 1
    return total

if __name__ == "__main__":
    limits = [60_000] * 4

    start = time.perf_counter()
    serial = [count_primes(n) for n in limits]
    print(f"one process : {time.perf_counter() - start:.2f}s", serial)

    start = time.perf_counter()
    with ProcessPoolExecutor() as pool:
        parallel = list(pool.map(count_primes, limits))
    print(f"process pool: {time.perf_counter() - start:.2f}s", parallel)
