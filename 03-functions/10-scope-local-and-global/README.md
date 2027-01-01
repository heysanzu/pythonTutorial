# Scope: Local and Global Variables

## Definition
**Scope** is the part of the program where a name can be used. A variable created inside a function is **local**: it exists only while the function runs. A variable created outside is **global**.

## Flowchart
```mermaid
flowchart TD
    A(["Python looks up a name"]) --> B{"Defined inside the current function?"}
    B -->|Yes| C["Use the local variable"]
    B -->|No| D{"Defined in an enclosing function?"}
    D -->|Yes| E["Use that variable"]
    D -->|No| F{"Defined at module level?"}
    F -->|Yes| G["Use the global variable"]
    F -->|No| H{"A built-in such as len?"}
    H -->|Yes| I["Use the built-in"]
    H -->|No| J["NameError"]
```
This search order is called **LEGB**: Local, Enclosing, Global, Built-in.

## Key points
- Assigning to a name inside a function makes it local, even if a global has the same name.
- `global name` lets a function change a global variable, use it sparingly.
- Prefer passing values in as arguments and sending results out with `return`.
