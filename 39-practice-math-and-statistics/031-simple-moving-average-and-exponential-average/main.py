data = [10, 12, 13, 12, 15, 16, 20, 18, 17, 21]
k, alpha = 3, 0.5
sma = [round(sum(data[i - k + 1:i + 1]) / k, 2) for i in range(k - 1, len(data))]
ema, s = [], data[0]
for x in data:
    s = alpha * x + (1 - alpha) * s
    ema.append(round(s, 2))
print("sma:", sma)
print("ema:", ema)
