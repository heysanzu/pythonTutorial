def radioactive_decay_remaining_amount(initial_amount, half_life, time):
    return initial_amount * 0.5 ** (time / half_life)

for initial_amount, half_life, time in [(100, 5, 10), (80, 3, 9), (50, 10, 25)]:
    print(f"initial_amount={initial_amount}, half_life={half_life}, time={time} -> {radioactive_decay_remaining_amount(initial_amount, half_life, time):.2f}")
