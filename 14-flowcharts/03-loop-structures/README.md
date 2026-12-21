# Loop Structures

Iteration: a block repeats while a condition stays true. The arrow that goes back up is the loop.

## While loop: print 1 to 5
```mermaid
flowchart TD
    A(["Start"]) --> B["i = 1"]
    B --> C{"i <= 5?"}
    C -->|Yes| D[/"Print i"/]
    D --> E["i = i + 1"]
    E --> C
    C -->|No| F(["End"])
```

## For loop: sum of 1 to n
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["total = 0"]
    C --> D["Take next i from 1..n"]
    D --> E{"More items?"}
    E -->|Yes| F["total = total + i"]
    F --> D
    E -->|No| G[/"Print total"/]
    G --> H(["End"])
```
