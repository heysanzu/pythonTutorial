# Grade Calculator

A ladder of decisions maps the average to a grade.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read marks of 3 subjects"/]
    B --> C["average = total / 3"]
    C --> D{"average >= 90?"}
    D -->|Yes| GA[/"Grade A"/]
    D -->|No| E{"average >= 75?"}
    E -->|Yes| GB[/"Grade B"/]
    E -->|No| F{"average >= 50?"}
    F -->|Yes| GC[/"Grade C"/]
    F -->|No| GF[/"Fail"/]
    GA --> Z(["End"])
    GB --> Z
    GC --> Z
    GF --> Z
```

## Algorithm
1. Read three marks and find the average
2. Check from the highest limit downwards and stop at the first match
