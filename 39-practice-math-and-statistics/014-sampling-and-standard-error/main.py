import random
import statistics

random.seed(4)
population = [random.gauss(50, 10) for _ in range(10000)]
means = [statistics.mean(random.sample(population, 100)) for _ in range(500)]
print(round(statistics.mean(population), 2), round(statistics.mean(means), 2))
print("standard error:", round(statistics.stdev(means), 2), "expected:", round(10 / 100 ** 0.5, 2))
