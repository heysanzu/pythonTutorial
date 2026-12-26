import heapq

def heap_sort(items):
    heap = items[:]
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]

print(heap_sort([9, 4, 7, 1, 8, 2, 6]))
