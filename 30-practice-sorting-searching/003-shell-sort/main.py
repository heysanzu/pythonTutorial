def shell_sort(items):
    items = items[:]
    gap = len(items) // 2
    while gap:
        for i in range(gap, len(items)):
            temp, j = items[i], i
            while j >= gap and items[j - gap] > temp:
                items[j] = items[j - gap]
                j -= gap
            items[j] = temp
        gap //= 2
    return items

print(shell_sort([12, 34, 54, 2, 3, 99, 17, 5]))
