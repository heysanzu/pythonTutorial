# Even or Odd

Decision on the remainder after dividing by 2.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read number n"/]
    B --> C{"n % 2 == 0?"}
    C -->|Yes| D[/"Print Even"/]
    C -->|No| E[/"Print Odd"/]
    D --> F(["End"])
    E --> F
```

## Algorithm
1. Read n
2. Find the remainder of n divided by 2
3. If the remainder is 0, n is even, otherwise it is odd
