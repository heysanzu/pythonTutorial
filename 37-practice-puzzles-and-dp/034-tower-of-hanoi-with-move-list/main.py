def hanoi(n, a="A", c="C", b="B", moves=None):
    moves = [] if moves is None else moves
    if n:
        hanoi(n - 1, a, b, c, moves)
        moves.append(f"{a}->{c}")
        hanoi(n - 1, b, c, a, moves)
    return moves

print(hanoi(3))
print(len(hanoi(8)), "moves for 8 disks")
