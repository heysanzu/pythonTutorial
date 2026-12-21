# Flowchart Symbols

A flowchart is a picture of an algorithm. Boxes are steps and arrows show the order.

| Shape | Name | Used for |
|-------|------|----------|
| Rounded box | Terminator | Start and End |
| Rectangle | Process | A calculation or assignment |
| Parallelogram | Input / Output | Reading or printing data |
| Diamond | Decision | A yes/no question with two exits |
| Arrow | Flow line | The direction of execution |

```mermaid
flowchart TD
    A(["Start or End"]) --> B["Process: total = a + b"]
    B --> C[/"Input or Output: print total"/]
    C --> D{"Decision: total > 10?"}
    D -->|Yes| E["Branch for Yes"]
    D -->|No| F["Branch for No"]
    E --> G(["End"])
    F --> G
```

## Rules for drawing
1. Start with one Start symbol and finish with one End symbol.
2. Flow goes top to bottom and left to right.
3. A decision has exactly two exits, labelled Yes and No.
4. Every box has at least one arrow in and one out (except Start and End).
5. Keep text short, one action per box.
