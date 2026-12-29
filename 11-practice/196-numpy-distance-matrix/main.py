import numpy as np

points = np.array([[0, 0], [3, 4], [6, 8], [1, 1]])
diff = points[:, None, :] - points[None, :, :]
print(np.sqrt((diff ** 2).sum(axis=2)).round(2))
