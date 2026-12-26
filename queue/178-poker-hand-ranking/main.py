from collections import Counter

def rank(hand):
    values = sorted("23456789TJQKA".index(c[0]) for c in hand)
    counts = sorted(Counter(values).values(), reverse=True)
    flush = len({c[1] for c in hand}) == 1
    straight = values == list(range(values[0], values[0] + 5))
    if straight and flush: return "straight flush"
    if counts == [4, 1]: return "four of a kind"
    if counts == [3, 2]: return "full house"
    if flush: return "flush"
    if straight: return "straight"
    if counts[0] == 3: return "three of a kind"
    if counts[:2] == [2, 2]: return "two pair"
    if counts[0] == 2: return "pair"
    return "high card"

for hand in (["9H", "TH", "JH", "QH", "KH"], ["2S", "2H", "2D", "KC", "KS"], ["3C", "3D", "5H", "5S", "9C"], ["2C", "5D", "7H", "9S", "KC"]):
    print(hand, rank(hand))
