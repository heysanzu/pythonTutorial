class Node:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def is_bst(n, lo=float("-inf"), hi=float("inf")):
    if not n:
        return True
    return lo < n.v < hi and is_bst(n.l, lo, n.v) and is_bst(n.r, n.v, hi)

print(is_bst(Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))))
print(is_bst(Node(8, Node(3, Node(1), Node(9)), Node(10))))
