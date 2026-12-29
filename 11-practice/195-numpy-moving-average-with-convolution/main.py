import numpy as np

data = np.array([10, 12, 13, 12, 15, 16, 20, 18, 17, 21], dtype=float)
window = np.ones(3) / 3
print(np.convolve(data, window, mode="valid").round(2))
