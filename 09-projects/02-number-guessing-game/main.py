import random

def ask(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a whole number.")

def play(low=1, high=100, tries=7):
    secret = random.randint(low, high)
    print(f"Guess the number between {low} and {high}. You have {tries} tries.")

    for attempt in range(1, tries + 1):
        guess = ask(f"Try {attempt}: ")
        if guess == secret:
            print(f"Correct, in {attempt} tries.")
            return
        print("Higher." if guess < secret else "Lower.")

    print(f"Out of tries. The number was {secret}.")

if __name__ == "__main__":
    play()
