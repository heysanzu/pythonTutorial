# Regex Tokenizer for a Calculator

**Problem:** Break an expression into numbers and operators.

**Idea:** Alternation with named groups labels each token.

## Example output
```text
[('num', '3.5'), ('op', '+'), ('op', '('), ('num', '4'), ('op', '*'), ('num', '12'), ('op', ')'), ('op', '-'), ('num', '7'), ('op', '/'), ('num', '2')]
```
