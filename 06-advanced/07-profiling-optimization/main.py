import cProfile
import io
import pstats
import timeit

data_list = list(range(100_000))
data_set = set(data_list)

slow = timeit.timeit(lambda: 99_999 in data_list, number=200)
fast = timeit.timeit(lambda: 99_999 in data_set, number=200)
print(f"list lookup: {slow:.4f}s  set lookup: {fast:.6f}s")

loop = timeit.timeit("s = 0\nfor i in range(1000): s += i", number=2000)
built_in = timeit.timeit("sum(range(1000))", number=2000)
print(f"loop: {loop:.4f}s  sum(): {built_in:.4f}s")

def work():
    return sorted(str(n) for n in range(60_000))

profiler = cProfile.Profile()
profiler.runcall(work)
report = io.StringIO()
pstats.Stats(profiler, stream=report).sort_stats("cumulative").print_stats(4)
print(report.getvalue())
