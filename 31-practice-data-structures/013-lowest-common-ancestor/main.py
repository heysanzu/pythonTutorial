class Node:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def lca(root, a, b):
    while root:
        if a < root.v and b < root.v:
            root = root.l
        elif a > root.v and b > root.v:
            root = root.r
        else:
            return root.v

tree = Node(20, Node(8, Node(4), Node(12, Node(10), Node(14))), Node(22))
print(lca(tree, 10, 14), lca(tree, 14, 8), lca(tree, 10, 22))
