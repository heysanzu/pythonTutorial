def common_prefix(words):
    if not words:
        return ""
    low, high = min(words), max(words)
    for i, ch in enumerate(low):
        if ch != high[i]:
            return low[:i]
    return low

print(repr(common_prefix(["flower", "flow", "flight"])))
print(repr(common_prefix(["dog", "racecar", "car"])))
print(repr(common_prefix(["interview", "internet", "internal"])))
