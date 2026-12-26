import numpy as np

rng = np.random.default_rng(42)
print(rng.random(3).round(3))
print(rng.integers(0, 100, 5))
print(rng.normal(50, 10, 4).round(1))
print(rng.choice(["a", "b", "c"], 5))
