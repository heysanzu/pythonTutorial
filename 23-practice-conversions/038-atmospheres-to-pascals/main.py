def atmospheres_to_pascals(atm):
    return atm * 101325

for atm in [1, 0.5, 2.5]:
    print(f"atm={atm} -> {atmospheres_to_pascals(atm):.2f}")
