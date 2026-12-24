def square_feet_to_square_metres(sq_ft):
    return sq_ft * 0.092903

for sq_ft in [100, 1000, 1500]:
    print(f"sq_ft={sq_ft} -> {square_feet_to_square_metres(sq_ft):.2f}")
