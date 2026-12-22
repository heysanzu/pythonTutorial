# Matplotlib Cheat Sheet

Charts in a few lines. Import it as `import matplotlib.pyplot as plt`.

## Chart types
| Code | Chart |
|------|-------|
| `plt.plot(x, y)` | line |
| `plt.bar(names, values)` | bars |
| `plt.barh(names, values)` | horizontal bars |
| `plt.scatter(x, y)` | dots |
| `plt.hist(data, bins=10)` | histogram |
| `plt.pie(values, labels=names)` | pie |
| `plt.boxplot(data)` | box plot |

## A complete chart
```python
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
sales = [12, 18, 15, 22, 30]

plt.figure(figsize=(6, 4))
plt.plot(days, sales, marker="o", label="Sales")
plt.title("Daily sales")
plt.xlabel("Day")
plt.ylabel("Units")
plt.grid(True)
plt.legend()
plt.show()
```

## Several charts
```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(days, sales)
axes[0].set_title("Line")
axes[1].bar(days, sales)
axes[1].set_title("Bar")
fig.tight_layout()
fig.savefig("charts.png", dpi=150)
```

## Style options
| Option | Example |
|--------|---------|
| Colour | `color="black"` |
| Line style | `linestyle="--"` |
| Marker | `marker="o"` |
| Size | `s=40` for scatter |
| Transparency | `alpha=0.5` |
| Axis range | `plt.xlim(0, 10)` |
| Save | `plt.savefig("a.png")` |
