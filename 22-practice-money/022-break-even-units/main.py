def break_even_units(fixed_costs, price_per_unit, cost_per_unit):
    return fixed_costs / (price_per_unit - cost_per_unit)

for fixed_costs, price_per_unit, cost_per_unit in [(10000, 50, 30), (25000, 120, 70), (600, 15, 9)]:
    print(f"fixed_costs={fixed_costs}, price_per_unit={price_per_unit}, cost_per_unit={cost_per_unit} -> {break_even_units(fixed_costs, price_per_unit, cost_per_unit):.2f}")
