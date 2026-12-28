import numpy as np

m = np.array([[1, 2, 3], [4, 5, 6]])
print(m + np.array([10, 20, 30]))
print(m * np.array([[1], [10]]))
print(np.arange(3)[:, None] + np.arange(3))
