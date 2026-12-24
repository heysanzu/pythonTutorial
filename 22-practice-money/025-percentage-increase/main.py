def percentage_increase(old_value, new_value):
    return (new_value - old_value) / old_value * 100

for old_value, new_value in [(50, 75), (200, 250), (80, 100)]:
    print(f"old_value={old_value}, new_value={new_value} -> {percentage_increase(old_value, new_value):.2f}")
