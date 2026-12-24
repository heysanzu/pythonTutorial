evil = [n for n in range(0, 40) if bin(n).count("1") % 2 == 0]
print(evil)
