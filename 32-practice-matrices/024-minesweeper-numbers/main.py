board = ["*..*", "....", ".*..", "...."]
rows, cols = len(board), len(board[0])
for r in range(rows):
    line = ""
    for c in range(cols):
        if board[r][c] == "*":
            line += "*"
        else:
            line += str(sum(board[r + dr][c + dc] == "*" for dr in (-1, 0, 1) for dc in (-1, 0, 1) if 0 <= r + dr < rows and 0 <= c + dc < cols))
    print(line)
