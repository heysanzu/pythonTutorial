# The elif Statement

## Definition
`elif` (short for "else if") lets you test **several conditions in order**. Python checks them from top to bottom and runs the first block whose condition is true. An optional `else` at the end catches everything else.

## Syntax
```python
if condition1:
    block1
elif condition2:
    block2
elif condition3:
    block3
else:
    block_default
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Condition 1?"}
    B -->|Yes| C["Run block 1"]
    B -->|No| D{"Condition 2?"}
    D -->|Yes| E["Run block 2"]
    D -->|No| F{"Condition 3?"}
    F -->|Yes| G["Run block 3"]
    F -->|No| H["Run the else block"]
    C --> I(["Next statement"])
    E --> I
    G --> I
    H --> I
```

## Example
```python
marks = 78
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"
```

## Key points
- Order matters: put the most specific condition first.
- As soon as one condition is true, the rest are not checked.
- You can use as many `elif` blocks as you need.
