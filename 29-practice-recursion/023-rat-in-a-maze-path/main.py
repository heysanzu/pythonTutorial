maze = ["S.#.....", ".##.###.", "....#...", ".####.#.", "......#E"]

def solve():
    rows, cols = len(maze), len(maze[0])
    start = next((r, c) for r in range(rows) for c in range(cols) if maze[r][c] == "S")
    path, seen = [], set()
    def go(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or maze[r][c] == "#" or (r, c) in seen:
            return False
        seen.add((r, c))
        path.append((r, c))
        if maze[r][c] == "E":
            return True
        if any(go(r + dr, c + dc) for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0))):
            return True
        path.pop()
        return False
    return path if go(*start) else None

result = solve()
print(len(result), "steps")
print(result)
