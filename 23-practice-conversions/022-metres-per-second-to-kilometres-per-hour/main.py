def metres_per_second_to_kilometres_per_hour(mps):
    return mps * 3.6

for mps in [1, 10, 27.78, 340]:
    print(f"mps={mps} -> {metres_per_second_to_kilometres_per_hour(mps):.2f}")
