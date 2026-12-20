import numpy as np

a = np.array([1, 2, 3, 4, 5, 6])
print(a * 2, a.mean(), a.std())

m = a.reshape(2, 3)
print(m, m.shape)
print(m.sum(axis=0), m.sum(axis=1))

print(a[a > 3])
print(m @ m.T)

print(np.zeros((2, 2)), np.arange(0, 10, 2), np.linspace(0, 1, 5))

rng = np.random.default_rng(42)
print(rng.normal(size=3))

column = np.array([[1], [2], [3]])
row = np.array([10, 20, 30])
print(column + row)
