import numpy as np

x = np.array([0, 1, 2, 3, 4])
y = np.array([1, 2.9, 9.1, 18.8, 33.2])
coeffs = np.polyfit(x, y, 2)
print(coeffs.round(3))
print(np.polyval(coeffs, 5).round(2))
