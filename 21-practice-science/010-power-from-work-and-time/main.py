def power_from_work_and_time(work, time):
    return work / time

for work, time in [(500, 10), (1200, 60), (75, 2.5)]:
    print(f"work={work}, time={time} -> {power_from_work_and_time(work, time):.2f}")
