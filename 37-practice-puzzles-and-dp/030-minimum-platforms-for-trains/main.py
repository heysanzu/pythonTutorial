def platforms(arrivals, departures):
    arrivals, departures = sorted(arrivals), sorted(departures)
    need = best = 0
    i = j = 0
    while i < len(arrivals):
        if arrivals[i] <= departures[j]:
            need += 1
            i += 1
        else:
            need -= 1
            j += 1
        best = max(best, need)
    return best

print(platforms([900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]))
