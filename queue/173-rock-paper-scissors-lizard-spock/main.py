BEATS = {"rock": ("scissors", "lizard"), "paper": ("rock", "spock"), "scissors": ("paper", "lizard"), "lizard": ("paper", "spock"), "spock": ("rock", "scissors")}

def winner(a, b):
    return "draw" if a == b else a if b in BEATS[a] else b

for a, b in (("rock", "lizard"), ("spock", "lizard"), ("paper", "paper"), ("scissors", "spock")):
    print(a, "vs", b, "->", winner(a, b))
