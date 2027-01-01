# sorted() with a key Function

## Definition
`sorted(items, key=function)` sorts by the value the **key function** returns for each item, not by the item itself.

## Syntax
```python
sorted(words, key=len)
sorted(people, key=lambda p: p["age"])
sorted(items, key=..., reverse=True)
```

## Flowchart
```mermaid
flowchart TD
    A(["sorted(items, key=f)"]) --> B["Call f once for every item"]
    B --> C["Sort the items by those results"]
    C --> D(["Return the items in the new order"])
```

## Key points
- A tuple key sorts by several fields: `key=lambda p: (p["grade"], p["name"])`.
- `operator.itemgetter` and `attrgetter` are fast ready-made key functions.
