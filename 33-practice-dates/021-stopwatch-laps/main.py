laps = [0.0, 12.4, 25.1, 36.8, 51.0]
times = [round(b - a, 1) for a, b in zip(laps, laps[1:])]
print("laps:", times)
print("best lap:", min(times), "average:", round(sum(times) / len(times), 2))
