def days_until_warmer(temps):
    result, stack = [0] * len(temps), []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result

print(days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]))
