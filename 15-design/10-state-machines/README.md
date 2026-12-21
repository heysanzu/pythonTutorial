# State Machines

A state machine lists every state something can be in and the events that move it to another state. It prevents impossible situations such as shipping an order that was never paid.

```mermaid
stateDiagram-v2
    [*] --> Created
    Created --> Paid : payment received
    Created --> Cancelled : cancel
    Paid --> Shipped : dispatch
    Paid --> Refunded : refund
    Shipped --> Delivered : arrive
    Delivered --> [*]
    Cancelled --> [*]
    Refunded --> [*]
```

## Why it helps
1. Every allowed move is written down, everything else is rejected.
2. Easy to test: one test per arrow.
3. The diagram doubles as documentation for the whole team.
