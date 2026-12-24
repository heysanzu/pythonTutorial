def inches_to_centimetres(inches):
    return inches * 2.54

for inches in [1, 12, 60, 5.9]:
    print(f"inches={inches} -> {inches_to_centimetres(inches):.2f}")
