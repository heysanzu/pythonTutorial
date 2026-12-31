squares = {n: n * n for n in range(1, 6)}
print(squares)
lengths = {w: len(w) for w in ["apple", "kiwi", "fig"]}
print(lengths)
marks = {"Ana": 88, "Raj": 35, "Lee": 95}
print({k: v for k, v in marks.items() if v >= 40})
print({v: k for k, v in {"a": 1, "b": 2}.items()})
print(dict(zip("abc", [1, 2, 3])))
