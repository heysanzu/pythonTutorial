# Number Guessing Game

The computer picks a secret number. The loop continues until the player guesses it or runs out of tries.

```mermaid
flowchart TD
    A(["Start"]) --> B["secret = random 1..100, tries = 0"]
    B --> C{"tries < 7?"}
    C -->|No| L[/"Print You lost, show secret"/]
    C -->|Yes| D[/"Read guess"/]
    D --> E["tries = tries + 1"]
    E --> F{"guess == secret?"}
    F -->|Yes| W[/"Print You win"/]
    F -->|No| G{"guess < secret?"}
    G -->|Yes| H[/"Print Higher"/]
    G -->|No| I[/"Print Lower"/]
    H --> C
    I --> C
    W --> Z(["End"])
    L --> Z
```
