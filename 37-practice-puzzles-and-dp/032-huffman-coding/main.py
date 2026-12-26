import heapq
from collections import Counter

def huffman(text):
    heap = [[freq, i, [ch, ""]] for i, (ch, freq) in enumerate(Counter(text).items())]
    heapq.heapify(heap)
    counter = len(heap)
    while len(heap) > 1:
        lo, hi = heapq.heappop(heap), heapq.heappop(heap)
        for pair in lo[2:]:
            pair[1] = "0" + pair[1]
        for pair in hi[2:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [lo[0] + hi[0], counter] + lo[2:] + hi[2:])
        counter += 1
    return {ch: code for ch, code in heap[0][2:]}

codes = huffman("abracadabra")
print(codes)
print("encoded bits:", sum(len(codes[c]) for c in "abracadabra"), "vs", 8 * len("abracadabra"))
