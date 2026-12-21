# Structural Patterns: Adapter, Facade and Proxy

- **Adapter**: make an incompatible interface fit the one you expect.
- **Facade**: one simple entry point in front of a complicated subsystem.
- **Proxy**: a stand-in object that controls access (lazy loading, caching, permissions).

```mermaid
classDiagram
    class Client
    class Target {
        <<interface>>
        +request()
    }
    class Adapter {
        +request()
    }
    class LegacyService {
        +old_request()
    }
    Client --> Target
    Target <|.. Adapter
    Adapter --> LegacyService : wraps
```
