# MVC Architecture

Split an application into three parts so each can change independently.

```mermaid
flowchart LR
    U(["User"]) -->|input| C["Controller"]
    C -->|updates| M["Model"]
    M -->|data| V["View"]
    V -->|output| U
    C -->|chooses| V
```

- **Model**: data and business rules.
- **View**: what the user sees.
- **Controller**: receives input, calls the model, picks the view.

Frameworks such as Django (MTV) and Flask apps follow the same idea.
