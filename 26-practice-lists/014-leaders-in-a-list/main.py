def leaders(nums):
    result, best = [], float("-inf")
    for n in reversed(nums):
        if n > best:
            result.append(n)
            best = n
    return result[::-1]

print(leaders([16, 17, 4, 3, 5, 2]))
