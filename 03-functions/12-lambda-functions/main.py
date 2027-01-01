square = lambda x: x * x
add = lambda a, b: a + b
print(square(7), add(3, 4))
print((lambda x: x + 1)(41))

people = [("Ana", 30), ("Raj", 22), ("Lee", 27)]
print(sorted(people, key=lambda p: p[1]))
print(max(people, key=lambda p: p[1]))

words = ["banana", "fig", "cherry"]
print(sorted(words, key=lambda w: len(w)))

pick = lambda n: "even" if n % 2 == 0 else "odd"
print([pick(n) for n in range(4)])
