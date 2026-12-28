import numpy as np

a = np.arange(1, 13).reshape(3, 4)
print(a)
print(a[1, 2], a[:, 0], a[0, 1:3])
print(a[a % 2 == 0])
a[a > 10] = 0
print(a)
