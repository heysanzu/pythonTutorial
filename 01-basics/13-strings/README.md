# Strings

## Definition
A **string** is a sequence of characters inside quotes. Strings are **immutable**: you cannot change a character in place, you create a new string instead.

## Syntax
```python
s = "Python"
s[0]        # 'P'   first character
s[-1]       # 'n'   last character
s[1:4]      # 'yth' slice from 1 up to 4
s[::-1]     # 'nohtyP' reversed
len(s)      # 6
```

## Flowchart
```mermaid
flowchart TD
    A(["Create a string"]) --> B{"What do you need?"}
    B -->|"One character"| C["Index: s[i]"]
    B -->|"A part of it"| D["Slice: s[start:stop:step]"]
    B -->|"Change or search it"| E["Call a string method"]
    E --> F["A new string is returned"]
    C --> G(["Use the result"])
    D --> G
    F --> G
```

## Key points
- The first index is `0`. Negative indexes count from the end.
- The stop value of a slice is not included.
- Triple quotes `"""..."""` make multi-line strings.
