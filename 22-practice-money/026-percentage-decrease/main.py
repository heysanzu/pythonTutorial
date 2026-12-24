def percentage_decrease(old_value, new_value):
    return (old_value - new_value) / old_value * 100

for old_value, new_value in [(75, 50), (250, 200), (100, 80)]:
    print(f"old_value={old_value}, new_value={new_value} -> {percentage_decrease(old_value, new_value):.2f}")
