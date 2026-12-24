def depth(item):
    if not isinstance(item, list):
        return 0
    return 1 + max((depth(x) for x in item), default=0)

print(depth([]), depth([1, 2]), depth([1, [2, [3]]]), depth([[[[]]]]))
