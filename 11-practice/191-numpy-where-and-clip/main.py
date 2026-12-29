import numpy as np

temps = np.array([12, 35, -5, 22, 41, 18])
print(np.where(temps > 30, "hot", "ok"))
print(np.clip(temps, 0, 30))
print(np.where(temps < 0, 0, temps))
