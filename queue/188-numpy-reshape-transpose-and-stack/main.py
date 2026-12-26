import numpy as np

a = np.arange(6)
print(a.reshape(2, 3))
print(a.reshape(3, 2).T)
print(np.vstack([a[:3], a[3:]]))
print(np.hstack([a[:3], a[3:]]))
