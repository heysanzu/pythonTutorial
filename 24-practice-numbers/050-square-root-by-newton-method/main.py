def newton_sqrt(n, steps=8):
    guess = n / 2
    for i in range(steps):
        guess = (guess + n / guess) / 2
        print(f"step {i + 1}: {guess:.10f}")
    return guess

newton_sqrt(2)
