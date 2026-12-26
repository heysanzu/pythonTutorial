from collections import deque

window = deque(maxlen=3)
for n in range(1, 8):
    window.append(n)
    print(n, list(window), sum(window) / len(window))
