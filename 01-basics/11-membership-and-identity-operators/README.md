# Membership and Identity Operators

## Definition
- **Membership** operators check whether a value is inside a collection: `in` and `not in`.
- **Identity** operators check whether two names point to the very same object: `is` and `is not`.

## Flowchart
```mermaid
flowchart TD
    A(["Which question?"]) --> B{"Is it inside a collection?"}
    B -->|Yes| C["Use in or not in"]
    C --> D["Search the collection"]
    D --> E["True or False"]
    B -->|No| F{"Is it the same object?"}
    F -->|Yes| G["Use is or is not"]
    G --> H["Compare the identities"]
    H --> E
```

## Key points
- `x in "text"` checks for a substring.
- `x in dictionary` checks the keys.
- Use `is None` to test for `None`, and `==` to compare values.
