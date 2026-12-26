from collections import deque

def solve(start, goal="12345678."):
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        board, moves = queue.popleft()
        if board == goal:
            return moves
        i = board.index(".")
        r, c = divmod(i, 3)
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                j = nr * 3 + nc
                lst = list(board)
                lst[i], lst[j] = lst[j], lst[i]
                nxt = "".join(lst)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, moves + 1))

print(solve("1234.5678"), solve("12.453786"), solve("12345678."))
