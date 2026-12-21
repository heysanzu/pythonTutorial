def convert(choice, t):
    if choice == 1:
        return t * 9 / 5 + 32
    elif choice == 2:
        return (t - 32) * 5 / 9
    return None

print(convert(1, 100))
print(convert(2, 212))
print(convert(3, 50))
