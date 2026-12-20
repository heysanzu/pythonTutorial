import random

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def judge(player, computer):
    if player == computer:
        return "draw"
    return "player" if BEATS[player] == computer else "computer"

random.seed(7)
score = {"player": 0, "computer": 0, "draw": 0}
for move in ["rock", "paper", "scissors", "rock", "paper"]:
    computer = random.choice(list(BEATS))
    result = judge(move, computer)
    score[result] += 1
    print(f"you: {move:<8} computer: {computer:<8} -> {result}")

print(score)
