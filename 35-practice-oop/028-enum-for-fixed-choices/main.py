from enum import Enum

class Day(Enum):
    MON = 1
    TUE = 2
    WED = 3

for d in Day:
    print(d.name, d.value)
print(Day(2), Day["WED"], Day.MON in Day)
