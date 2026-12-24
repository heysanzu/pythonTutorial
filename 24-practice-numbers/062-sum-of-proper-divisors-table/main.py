for n in range(1, 21):
    divs = [d for d in range(1, n) if n % d == 0]
    print(f"{n:>2}: {sum(divs):>2}  {divs}")
