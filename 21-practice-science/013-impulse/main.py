def impulse(force, time):
    return force * time

for force, time in [(50, 0.2), (100, 0.05), (20, 3)]:
    print(f"force={force}, time={time} -> {impulse(force, time):.2f}")
