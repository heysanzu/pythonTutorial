import numpy as np

a = np.array([[2, 1], [5, 3]])
b = np.array([[1, 2], [3, 4]])
print(a @ b)
print(round(np.linalg.det(a), 2))
print(np.linalg.inv(a).round(2))
print(np.linalg.solve(a, np.array([4, 11])))
