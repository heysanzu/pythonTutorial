import heapq

def merge(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result + a[i:] + b[j:]

left, right = [1, 4, 9, 12], [2, 3, 10, 15, 20]
print(merge(left, right))
print(list(heapq.merge(left, right)))
