# Sequence Diagrams

A sequence diagram shows how objects talk to each other over time. Time runs from top to bottom.

```mermaid
sequenceDiagram
    actor User
    participant App
    participant Auth as Auth Service
    participant DB as Database

    User->>App: Enter username and password
    App->>Auth: login(username, password)
    Auth->>DB: find user
    DB-->>Auth: user record
    alt password matches
        Auth-->>App: token
        App-->>User: Show dashboard
    else wrong password
        Auth-->>App: error
        App-->>User: Show error message
    end
```

## Reading the diagram
- Vertical lines are participants, arrows are messages.
- A solid arrow is a call, a dashed arrow is a reply.
- `alt` / `else` shows a choice, `loop` shows repetition.

Use sequence diagrams to plan APIs, login flows and payments, where order matters.
