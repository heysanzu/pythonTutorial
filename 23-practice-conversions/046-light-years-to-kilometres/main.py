KM_PER_LIGHT_YEAR = 9.4607e12

def light_years_to_km(ly):
    return ly * KM_PER_LIGHT_YEAR

for name, ly in (("one light year", 1), ("Proxima Centauri", 4.24), ("Sirius", 8.6), ("Andromeda galaxy", 2.5e6)):
    print(f"{name}: {light_years_to_km(ly):.3e} km")
