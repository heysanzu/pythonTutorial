# Creational Patterns: Builder and Prototype

Creational patterns are about creating objects in a clean way.

- **Builder**: build a complex object step by step, with readable chained calls.
- **Prototype**: create a new object by copying an existing one.

```mermaid
classDiagram
    class PizzaBuilder {
        +size(s) PizzaBuilder
        +topping(t) PizzaBuilder
        +build() Pizza
    }
    class Pizza {
        +str size
        +list toppings
    }
    PizzaBuilder --> Pizza : creates
```
