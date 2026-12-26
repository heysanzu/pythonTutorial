def century(year):
    return (year - 1) // 100 + 1

for year in (1, 100, 101, 1999, 2000, 2026):
    print(year, "century", century(year), "decade", year // 10 * 10)
