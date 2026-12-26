class Node:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def height(n):
    return 0 if not n else 1 + max(height(n.l), height(n.r))

def size(n):
    return 0 if not n else 1 + size(n.l) + size(n.r)

tree = Node(1, Node(2, Node(4), Node(5, Node(7))), Node(3, None, Node(6)))
print("height:", height(tree), "size:", size(tree))
