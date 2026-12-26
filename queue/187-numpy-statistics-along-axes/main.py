import numpy as np

scores = np.array([[80, 90, 70], [60, 75, 95], [88, 92, 79]])
print("per student:", scores.mean(axis=1).round(2))
print("per subject:", scores.mean(axis=0).round(2))
print(scores.max(), scores.argmax(), scores.std().round(2))
