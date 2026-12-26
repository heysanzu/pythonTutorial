def show(word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in word)

def play(word, guesses, lives=6):
    guessed = set()
    for letter in guesses:
        guessed.add(letter)
        if letter not in word:
            lives -= 1
        print(f"{letter}: {show(word, guessed)}  lives {lives}")
        if all(ch in guessed for ch in word):
            return "won"
        if lives == 0:
            return "lost"
    return "unfinished"

print(play("python", list("eaoptyhn")))
