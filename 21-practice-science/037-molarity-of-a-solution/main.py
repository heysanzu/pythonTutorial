def molarity_of_a_solution(moles, litres):
    return moles / litres

for moles, litres in [(0.5, 2), (1, 0.25), (2.5, 5)]:
    print(f"moles={moles}, litres={litres} -> {molarity_of_a_solution(moles, litres):.2f}")
