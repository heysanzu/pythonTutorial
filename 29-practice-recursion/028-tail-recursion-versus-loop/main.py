import sys

def recursive_sum(n):
    return 0 if n == 0 else n + recursive_sum(n - 1)

def loop_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("limit:", sys.getrecursionlimit())
print(recursive_sum(500), loop_sum(500))
try:
    recursive_sum(100000)
except RecursionError:
    print("recursion too deep, but the loop gives", loop_sum(100000))
