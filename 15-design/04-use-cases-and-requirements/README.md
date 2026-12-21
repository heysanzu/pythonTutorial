# Use Cases and Requirements

Before design, write down **who** uses the system and **what** they need.

```mermaid
flowchart LR
    S(["Student"])
    T(["Teacher"])
    A(["Admin"])
    S --> U1["View results"]
    S --> U2["Download certificate"]
    T --> U3["Enter marks"]
    T --> U1
    A --> U4["Manage users"]
    A --> U3
```

## Functional requirements
What the system must do. Example: "A teacher can enter marks for a student."

## Non-functional requirements
How well it must do it: speed, security, reliability, usability.

## User story format
> As a **student**, I want to **view my results**, so that I **know my progress**.

## Checklist before coding
1. List the actors.
2. List the use cases for each actor.
3. Mark must-have and nice-to-have features.
4. Draw the main flow as a flowchart or sequence diagram.
