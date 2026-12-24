def what_percent_is_one_number_of_another(part, whole):
    return part / whole * 100

for part, whole in [(25, 200), (45, 60), (7, 50)]:
    print(f"part={part}, whole={whole} -> {what_percent_is_one_number_of_another(part, whole):.2f}")
