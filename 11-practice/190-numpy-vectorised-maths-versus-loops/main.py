import numpy as np
import time

x = np.arange(1_000_000, dtype=float)
start = time.perf_counter()
loop = sum(v * v for v in x)
t_loop = time.perf_counter() - start
start = time.perf_counter()
vec = (x * x).sum()
t_vec = time.perf_counter() - start
print(loop == vec, "vectorised is faster:", t_vec < t_loop)
