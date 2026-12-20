# Stack and Queue

- **Stack**: last in, first out (LIFO). Think of a pile of plates. Uses: undo, bracket matching.
- **Queue**: first in, first out (FIFO). Think of a ticket line. Uses: task scheduling, BFS.

In Python a `list` works as a stack (`append`, `pop`). Use `collections.deque` for queues, since `list.pop(0)` is slow.
