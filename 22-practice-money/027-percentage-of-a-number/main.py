def percentage_of_a_number(number, percent):
    return number * percent / 100

for number, percent in [(200, 15), (450, 40), (80, 12.5)]:
    print(f"number={number}, percent={percent} -> {percentage_of_a_number(number, percent):.2f}")
