# deque

## Definition
A `deque` (double ended queue, said "deck") is a list-like container with **fast adds and removes at both ends**. It is the right tool for queues.

## Syntax
```python
from collections import deque
q = deque([1, 2, 3])
q.append(4)         # right end
q.appendleft(0)     # left end
q.pop()             # remove right
q.popleft()         # remove left
```

## Flowchart
```mermaid
flowchart TD
    A(["Need a queue or a sliding window"]) --> B{"Which end?"}
    B -->|"Add at the back"| C["append(x)"]
    B -->|"Add at the front"| D["appendleft(x)"]
    B -->|"Take from the front"| E["popleft()"]
    B -->|"Take from the back"| F["pop()"]
```

## Key points
- `list.pop(0)` is slow for big lists, `deque.popleft()` is fast.
- `deque(maxlen=n)` keeps only the last `n` items.
