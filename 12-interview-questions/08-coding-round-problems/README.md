# Coding Round Problems with Solutions

Try each one yourself before reading the answer.

### 1. Reverse a string
```python
def reverse(text):
    return text[::-1]

print(reverse("python"))
```

### 2. Check for a palindrome
```python
def is_palindrome(text):
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))
```

### 3. Find the first non-repeating character
```python
from collections import Counter

def first_unique(text):
    counts = Counter(text)
    return next((c for c in text if counts[c] == 1), None)

print(first_unique("swiss"))
```

### 4. Two sum
Return indices of two numbers that add up to a target. A dictionary gives O(n).
```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i

print(two_sum([2, 7, 11, 15], 9))
```

### 5. FizzBuzz
```python
for n in range(1, 16):
    print("FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0 else "Buzz" if n % 5 == 0 else n)
```

### 6. Check balanced brackets
```python
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs and (not stack or stack.pop() != pairs[ch]):
            return False
    return not stack

print(balanced("{[()]}"))
```

### 7. Group anagrams
```python
from collections import defaultdict

def group(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())

print(group(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

### 8. Flatten a nested list
```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))
```

### 9. Find the missing number from 1 to n
```python
def missing(nums):
    n = len(nums) + 1
    return n * (n + 1) // 2 - sum(nums)

print(missing([1, 2, 4, 5]))
```

### 10. Longest substring without repeating characters
Sliding window with a dictionary of last positions.
```python
def longest_unique(text):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(text):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best

print(longest_unique("abcabcbb"))
```

### 11. Merge two sorted lists
```python
import heapq
print(list(heapq.merge([1, 4, 9], [2, 3, 10])))
```

### 12. Count word frequency
```python
from collections import Counter
print(Counter("to be or not to be".split()).most_common(2))
```
