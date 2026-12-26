# Infix to Postfix Conversion

**Problem:** Turn 3 + 4 * 2 into 3 4 2 * +.

**Idea:** The shunting yard algorithm with an operator stack.

## Example output
```text
3 + 4 * 2 -> 3 4 2 * +
( 1 + 2 ) * ( 3 + 4 ) -> 1 2 + 3 4 + *
10 - 4 - 3 -> 10 4 - 3 -
```
