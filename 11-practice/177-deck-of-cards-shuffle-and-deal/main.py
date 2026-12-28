import random

suits = "SHDC"
ranks = "A23456789TJQK"
deck = [r + s for s in suits for r in ranks]
random.seed(21)
random.shuffle(deck)
print(len(deck), deck[:5])
hands = [deck[i::4][:5] for i in range(4)]
for i, hand in enumerate(hands, start=1):
    print("player", i, hand)
