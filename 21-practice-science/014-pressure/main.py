def pressure(force, area):
    return force / area

for force, area in [(100, 2), (500, 0.25), (20, 4)]:
    print(f"force={force}, area={area} -> {pressure(force, area):.2f}")
