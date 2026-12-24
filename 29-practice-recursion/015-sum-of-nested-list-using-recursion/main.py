def nested_sum(item):
    if isinstance(item, list):
        return sum(nested_sum(x) for x in item)
    return item

print(nested_sum([1, [2, 3, [4]], 5, [[6]]]))
