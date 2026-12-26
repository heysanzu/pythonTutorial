def lucky_numbers(limit):
    numbers = list(range(1, limit + 1, 2))
    index = 1
    while index < len(numbers):
        step = numbers[index]
        if step > len(numbers):
            break
        del numbers[step - 1::step]
        index += 1
    return numbers

print(lucky_numbers(100))
