def light_years_to_kilometres(light_years):
    return light_years * 9.461e12 / 1e12

for light_years in [1, 4.37, 100]:
    print(f"light_years={light_years} -> {light_years_to_kilometres(light_years):.2f}")
