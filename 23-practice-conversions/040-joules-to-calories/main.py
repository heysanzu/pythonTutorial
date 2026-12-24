def joules_to_calories(joules):
    return joules / 4.184

for joules in [4.184, 1000, 4184]:
    print(f"joules={joules} -> {joules_to_calories(joules):.2f}")
