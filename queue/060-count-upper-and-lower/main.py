def classify(text):
    counts = {"upper": 0, "lower": 0, "digits": 0, "spaces": 0, "other": 0}
    for ch in text:
        if ch.isupper():
            counts["upper"] += 1
        elif ch.islower():
            counts["lower"] += 1
        elif ch.isdigit():
            counts["digits"] += 1
        elif ch.isspace():
            counts["spaces"] += 1
        else:
            counts["other"] += 1
    return counts

print(classify("Hello World 2026! Python3"))
