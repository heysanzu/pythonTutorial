from collections import deque

tree = (1, (2, (4, None, None), (5, None, None)), (3, None, (6, None, None)))

def inorder(t):
    return [] if not t else inorder(t[1]) + [t[0]] + inorder(t[2])

def preorder(t):
    return [] if not t else [t[0]] + preorder(t[1]) + preorder(t[2])

def postorder(t):
    return [] if not t else postorder(t[1]) + postorder(t[2]) + [t[0]]

def level_order(t):
    out, queue = [], deque([t])
    while queue:
        node = queue.popleft()
        if node:
            out.append(node[0])
            queue += [node[1], node[2]]
    return out

print("inorder:   ", inorder(tree))
print("preorder:  ", preorder(tree))
print("postorder: ", postorder(tree))
print("level order:", level_order(tree))
