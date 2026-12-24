def calories_to_joules(calories):
    return calories * 4.184

for calories in [1, 100, 2000]:
    print(f"calories={calories} -> {calories_to_joules(calories):.2f}")
