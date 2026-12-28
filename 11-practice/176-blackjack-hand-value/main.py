def hand_value(cards):
    values = {"A": 11, "K": 10, "Q": 10, "J": 10}
    total = sum(values.get(c, int(c) if c.isdigit() else 0) for c in cards)
    aces = cards.count("A")
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

for hand in (["A", "K"], ["A", "A", "9"], ["10", "7", "5"], ["5", "4", "A"], ["A", "A", "A", "A"]):
    print(hand, hand_value(hand))
