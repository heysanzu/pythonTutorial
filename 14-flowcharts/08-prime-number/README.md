# Prime Number Check

A prime is greater than 1 and divisible only by 1 and itself.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C{"n < 2?"}
    C -->|Yes| N[/"Print Not prime"/]
    C -->|No| D["i = 2"]
    D --> E{"i * i <= n?"}
    E -->|No| P[/"Print Prime"/]
    E -->|Yes| F{"n % i == 0?"}
    F -->|Yes| N
    F -->|No| G["i = i + 1"]
    G --> E
    N --> Z(["End"])
    P --> Z
```

## Algorithm
1. Numbers below 2 are not prime
2. Try divisors from 2 while i x i is at most n
3. If any divisor divides n exactly, it is not prime
4. If none does, it is prime
