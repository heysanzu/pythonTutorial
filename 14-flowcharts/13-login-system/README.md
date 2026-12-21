# Login System with Three Attempts

A loop with a counter and an early exit.

```mermaid
flowchart TD
    A(["Start"]) --> B["attempts = 0"]
    B --> C{"attempts < 3?"}
    C -->|No| L[/"Print Account locked"/]
    C -->|Yes| D[/"Enter username and password"/]
    D --> E{"Credentials correct?"}
    E -->|Yes| S[/"Print Login successful"/]
    E -->|No| F["attempts = attempts + 1"]
    F --> C
    S --> Z(["End"])
    L --> Z
```

## Algorithm
1. Allow at most three tries
2. On a correct login, stop and welcome the user
3. After three failures, lock the account
