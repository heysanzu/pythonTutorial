outcomes = [(-1, 18 / 37), (1, 18 / 37)]
print("even money roulette bet:", round(sum(v * p for v, p in outcomes), 4))
lottery = [(-10, 0.99), (500, 0.009), (5000, 0.001)]
print("lottery ticket:", round(sum(v * p for v, p in lottery), 2))
