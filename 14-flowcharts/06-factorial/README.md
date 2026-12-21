# Factorial of a Number

n! = n x (n-1) x ... x 1, and 0! = 1. A loop multiplies a running result.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["fact = 1, i = 1"]
    C --> D{"i <= n?"}
    D -->|Yes| E["fact = fact * i"]
    E --> F["i = i + 1"]
    F --> D
    D -->|No| G[/"Print fact"/]
    G --> H(["End"])
```

## Algorithm
1. Read n
2. Set fact to 1 and i to 1
3. While i is at most n, multiply fact by i and add 1 to i
4. Print fact
