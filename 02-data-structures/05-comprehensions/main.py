squares = [n * n for n in range(1, 8)]
print(squares)

evens = [n for n in range(20) if n % 2 == 0]
print(evens)

words = ["python", "java", "go"]
lengths = {w: len(w) for w in words}
print(lengths)

unique_lengths = {len(w) for w in words}
print(unique_lengths)

pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
print(pairs)

total = sum(n for n in range(1_000_000))
print(total)
