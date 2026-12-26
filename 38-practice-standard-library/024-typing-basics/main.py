from typing import Optional, get_type_hints

def find(items: list[int], target: int) -> Optional[int]:
    return items.index(target) if target in items else None

print(get_type_hints(find))
print(find([4, 5, 6], 5), find([4, 5, 6], 9))
