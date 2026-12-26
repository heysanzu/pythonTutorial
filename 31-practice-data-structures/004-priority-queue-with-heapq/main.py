import heapq

tasks = []
for priority, name in ((3, "write report"), (1, "fix bug"), (2, "review code"), (1, "deploy")):
    heapq.heappush(tasks, (priority, name))
while tasks:
    print(heapq.heappop(tasks))
