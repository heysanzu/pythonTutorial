key = ["b", "a", "d", "c", "b"]
for name, answers in (("Ana", ["b", "a", "d", "c", "a"]), ("Raj", ["b", "b", "d", "a", "b"]), ("Lee", ["b", "a", "d", "c", "b"])):
    score = sum(a == k for a, k in zip(answers, key))
    print(f"{name:<4}{score}/{len(key)} {'#' * score}")
