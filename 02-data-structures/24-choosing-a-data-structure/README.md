# Choosing a Data Structure

## Definition
Every data structure is good at something. Picking the right one makes code shorter and faster.

| Need | Use |
|------|-----|
| An ordered group that you change | `list` |
| A fixed record that must not change | `tuple` |
| Unique items, fast membership tests | `set` |
| Look something up by a key | `dict` |
| Count things | `Counter` |
| A queue | `deque` |

## Flowchart
```mermaid
flowchart TD
    A(["What are you storing?"]) --> B{"Do you look items up by a name or key?"}
    B -->|Yes| C["dict"]
    B -->|No| D{"Must every item be unique?"}
    D -->|Yes| E["set"]
    D -->|No| F{"Will the collection change?"}
    F -->|Yes| G{"Add and remove at the front often?"}
    G -->|Yes| H["deque"]
    G -->|No| I["list"]
    F -->|No| J["tuple"]
```

## Key points
- Start with a `list`, change only when you have a reason.
- `x in list` is slow on large data, `x in set` is fast.
