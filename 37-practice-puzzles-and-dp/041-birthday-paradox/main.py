def probability(people):
    different = 1.0
    for i in range(people):
        different *= (365 - i) / 365
    return 1 - different

for n in (10, 23, 30, 50, 70):
    print(n, round(probability(n), 4))
