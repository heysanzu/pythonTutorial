import heapq

tasks = []
for priority, name in ((3, "email"), (1, "deploy"), (2, "review"), (1, "backup")):
    heapq.heappush(tasks, (priority, name))
print([heapq.heappop(tasks) for _ in range(len(tasks))])
