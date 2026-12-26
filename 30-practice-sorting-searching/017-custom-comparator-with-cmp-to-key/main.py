from functools import cmp_to_key

def compare(a, b):
    return int(b + a) - int(a + b)

numbers = ["3", "30", "34", "5", "9"]
print("".join(sorted(numbers, key=cmp_to_key(compare))))
