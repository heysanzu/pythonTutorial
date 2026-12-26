class Node:
    def __init__(self, value):
        self.value, self.next = value, None

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

nodes = [Node(i) for i in range(5)]
for a, b in zip(nodes, nodes[1:]):
    a.next = b
print(has_cycle(nodes[0]))
nodes[4].next = nodes[2]
print(has_cycle(nodes[0]))
