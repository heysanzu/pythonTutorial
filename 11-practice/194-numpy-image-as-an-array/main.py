import numpy as np

img = np.array([[0, 64, 128, 255], [255, 128, 64, 0], [0, 255, 0, 255]], dtype=np.uint8)
print(img.shape, img.dtype)
print(255 - img)
print((img > 100).astype(int))
print(np.fliplr(img))
