from collections import deque

d = deque([2, 3, 4])
d.appendleft(1)
d.append(5)
print(d)
print(d.popleft(), d.pop())
d.rotate(1)
print(d)
d.extendleft([9, 8])
print(d)
