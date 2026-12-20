import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
rng = np.random.default_rng(1)

fig, axes = plt.subplots(1, 3, figsize=(14, 4))

axes[0].plot(x, np.sin(x), label="sin")
axes[0].plot(x, np.cos(x), label="cos")
axes[0].set_title("Line")
axes[0].legend()

axes[1].bar(["A", "B", "C"], [12, 7, 15], color="grey")
axes[1].set_title("Bar")

axes[2].scatter(rng.normal(size=80), rng.normal(size=80), color="black", s=12)
axes[2].set_title("Scatter")

fig.tight_layout()
fig.savefig("charts.png", dpi=120)
print("saved charts.png")
