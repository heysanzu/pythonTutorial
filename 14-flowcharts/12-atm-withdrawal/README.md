# ATM Withdrawal

A realistic flow with several checks before money is given.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Enter PIN"/]
    B --> C{"PIN correct?"}
    C -->|No| X[/"Print Wrong PIN"/]
    C -->|Yes| D[/"Enter amount"/]
    D --> E{"amount <= balance?"}
    E -->|No| Y[/"Print Insufficient balance"/]
    E -->|Yes| F{"amount % 100 == 0?"}
    F -->|No| W[/"Print Enter a multiple of 100"/]
    F -->|Yes| G["balance = balance - amount"]
    G --> H[/"Print Collect cash and new balance"/]
    X --> Z(["End"])
    Y --> Z
    W --> Z
    H --> Z
```

## Algorithm
1. Check the PIN
2. Check enough balance
3. Check the note denomination
4. Deduct and dispense
