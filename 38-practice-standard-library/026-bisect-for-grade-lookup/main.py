import bisect

breakpoints = [40, 60, 75, 90]
grades = "FDCBA"
for score in (35, 40, 59, 60, 74, 75, 89, 90, 100):
    print(score, grades[bisect.bisect(breakpoints, score)])
