def cost_per_unit(total_cost, units):
    return total_cost / units

for total_cost, units in [(240, 12), (1999, 24), (75.5, 5)]:
    print(f"total_cost={total_cost}, units={units} -> {cost_per_unit(total_cost, units):.2f}")
