from operator import itemgetter

words = ["banana", "fig", "cherry", "kiwi"]
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))

people = [{"name": "Ana", "age": 30}, {"name": "Raj", "age": 22}, {"name": "Lee", "age": 27}]
print([p["name"] for p in sorted(people, key=lambda p: p["age"])])
print(sorted([("Ana", 3), ("Raj", 1), ("Lee", 2)], key=itemgetter(1)))

students = [("Raj", "B"), ("Ana", "A"), ("Lee", "B"), ("Mia", "A")]
print(sorted(students, key=lambda s: (s[1], s[0])))
print(sorted(["b", "A", "c", "D"], key=str.lower))
