WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def show(board):
    for row in range(0, 9, 3):
        print(" | ".join(board[row:row + 3]))
        if row < 6:
            print("--+---+--")

def winner(board):
    for a, b, c in WINS:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

def ask_move(board, player):
    while True:
        choice = input(f"Player {player}, pick 1-9: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 9 and board[int(choice) - 1] == " ":
            return int(choice) - 1
        print("Pick a free square between 1 and 9.")

def play():
    board, player = [" "] * 9, "X"
    for _ in range(9):
        show(board)
        board[ask_move(board, player)] = player
        if winner(board):
            show(board)
            print(f"Player {player} wins.")
            return
        player = "O" if player == "X" else "X"
    show(board)
    print("It is a draw.")

if __name__ == "__main__":
    play()
