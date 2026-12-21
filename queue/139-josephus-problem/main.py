def josephus(n, k):
    people = list(range(1, n + 1))
    index = 0
    order = []
    while people:
        index = (index + k - 1) % len(people)
        order.append(people.pop(index))
    return order

order = josephus(7, 3)
print("elimination order:", order)
print("survivor:", order[-1])
