# Password Validator

Every rule must pass. The first failed rule explains the problem.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read password"/]
    B --> C{"length >= 8?"}
    C -->|No| X[/"Too short"/]
    C -->|Yes| D{"has a digit?"}
    D -->|No| Y[/"Add a digit"/]
    D -->|Yes| E{"has an uppercase letter?"}
    E -->|No| W[/"Add an uppercase letter"/]
    E -->|Yes| V[/"Password accepted"/]
    X --> Z(["End"])
    Y --> Z
    W --> Z
    V --> Z
```
