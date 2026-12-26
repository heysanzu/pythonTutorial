import numpy as np

a = np.array([30, 10, 50, 20, 40])
print(np.sort(a), np.argsort(a))
print(np.searchsorted(np.sort(a), [15, 35, 60]))
print(np.unique([3, 1, 2, 3, 1]), np.cumsum(a))
