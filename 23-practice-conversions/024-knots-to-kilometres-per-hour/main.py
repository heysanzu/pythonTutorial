def knots_to_kilometres_per_hour(knots):
    return knots * 1.852

for knots in [1, 10, 25, 100]:
    print(f"knots={knots} -> {knots_to_kilometres_per_hour(knots):.2f}")
