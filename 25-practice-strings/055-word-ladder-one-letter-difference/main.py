def one_apart(a, b):
    return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1

for pair in (("cold", "cord"), ("cold", "warm"), ("cat", "cats"), ("hit", "hot")):
    print(pair, one_apart(*pair))
