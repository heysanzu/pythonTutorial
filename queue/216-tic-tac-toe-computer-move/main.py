LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def best_move(board, me, other):
    for player in (me, other):
        for a, b, c in LINES:
            cells = [board[a], board[b], board[c]]
            if cells.count(player) == 2 and cells.count(" ") == 1:
                return (a, b, c)[cells.index(" ")]
    return 4 if board[4] == " " else board.index(" ")

print(best_move(list("XX O  O  "), "O", "X"))
print(best_move(list("XX    O  "), "O", "X"))
print(best_move(list("X        "), "O", "X"))
