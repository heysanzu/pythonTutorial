def play(secret, guesses, max_tries=7):
    for tries, guess in enumerate(guesses[:max_tries], start=1):
        if guess == secret:
            return f"You win in {tries} tries"
        print("Higher" if guess < secret else "Lower")
    return f"You lost, the number was {secret}"

print(play(42, [50, 25, 40, 45, 42]))
print(play(7, [1, 2, 3, 4, 5, 6, 8, 9]))
