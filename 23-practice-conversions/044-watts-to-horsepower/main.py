def watts_to_horsepower(watts):
    return watts / 745.7

for watts in [745.7, 1500, 100000]:
    print(f"watts={watts} -> {watts_to_horsepower(watts):.2f}")
