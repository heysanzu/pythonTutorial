import random

def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = random.choice(items)
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    larger = [x for x in items if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)

data = [38, 27, 43, 3, 9, 82, 10, 3]
print(quick_sort(data))

big = [random.randint(0, 1000) for _ in range(5000)]
print(quick_sort(big) == sorted(big))
