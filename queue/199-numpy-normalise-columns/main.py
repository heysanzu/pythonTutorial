import numpy as np

data = np.array([[1, 200], [2, 300], [3, 400], [4, 500]], dtype=float)
z = (data - data.mean(axis=0)) / data.std(axis=0)
print(z.round(3))
print(z.mean(axis=0).round(6), z.std(axis=0).round(6))
