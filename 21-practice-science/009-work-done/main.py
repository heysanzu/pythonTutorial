def work_done(force, distance):
    return force * distance

for force, distance in [(10, 5), (25, 2.5), (100, 0.5)]:
    print(f"force={force}, distance={distance} -> {work_done(force, distance):.2f}")
