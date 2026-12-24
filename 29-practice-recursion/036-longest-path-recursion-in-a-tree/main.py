def height(node):
    if node is None:
        return 0
    value, left, right = node
    return 1 + max(height(left), height(right))

tree = (1, (2, (4, None, None), None), (3, None, (5, (6, None, None), None)))
print(height(tree))
