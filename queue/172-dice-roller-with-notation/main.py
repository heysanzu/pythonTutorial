import random
import re

random.seed(12)

def roll(spec):
    count, sides, bonus = re.fullmatch(r"(\d+)d(\d+)([+-]\d+)?", spec).groups()
    rolls = [random.randint(1, int(sides)) for _ in range(int(count))]
    return rolls, sum(rolls) + int(bonus or 0)

for spec in ("1d20", "3d6+2", "2d10-1", "4d4"):
    print(spec, roll(spec))
