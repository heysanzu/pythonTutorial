def millilitres_to_fluid_ounces(ml):
    return ml * 0.033814

for ml in [100, 250, 500, 1000]:
    print(f"ml={ml} -> {millilitres_to_fluid_ounces(ml):.2f}")
