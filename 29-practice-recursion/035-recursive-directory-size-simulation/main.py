tree = {"src": {"main.py": 120, "utils": {"a.py": 40, "b.py": 60}}, "README.md": 15, "data": {}}

def size(node):
    return node if isinstance(node, int) else sum(size(child) for child in node.values())

print(size(tree), size(tree["src"]), size(tree["data"]))
