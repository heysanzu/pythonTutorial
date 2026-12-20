data = [4, 1, 4, 2, 1, 9, 2, 7]

print(list(set(data)))
print(list(dict.fromkeys(data)))

def unique(items):
    seen, result = set(), []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

print(unique(data))
print(unique("mississippi"))
