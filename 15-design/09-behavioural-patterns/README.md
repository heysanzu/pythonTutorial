# Behavioural Patterns: Command and State

- **Command**: wrap a request as an object so it can be queued, logged or undone.
- **State**: an object changes its behaviour when its internal state changes.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Playing : press play
    Playing --> Paused : press pause
    Paused --> Playing : press play
    Playing --> Idle : press stop
    Paused --> Idle : press stop
```
