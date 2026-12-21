# If-Else Structure

Selection: the program takes one of two paths depending on a condition.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read marks"/]
    B --> C{"marks >= 40?"}
    C -->|Yes| D[/"Print Pass"/]
    C -->|No| E[/"Print Fail"/]
    D --> F(["End"])
    E --> F
```

## Algorithm
1. Start
2. Read marks
3. If marks is 40 or more, print Pass
4. Otherwise print Fail
5. End

## Pseudocode
```text
READ marks
IF marks >= 40 THEN
    PRINT "Pass"
ELSE
    PRINT "Fail"
END IF
```
