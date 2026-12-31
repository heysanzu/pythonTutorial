from collections import deque

q = deque([1, 2, 3])
q.append(4)
q.appendleft(0)
print(q)
print(q.popleft(), q.pop(), q)
q.rotate(1)
print(q)

last_three = deque(maxlen=3)
for n in range(1, 8):
    last_three.append(n)
print(list(last_three))

tasks = deque(["write", "test", "ship"])
while tasks:
    print("doing", tasks.popleft())
