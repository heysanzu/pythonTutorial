def handle(command):
    match command:
        case "start":
            return "Starting"
        case "stop" | "halt":
            return "Stopping"
        case _:
            return "Unknown command"

for c in ("start", "halt", "jump"):
    print(c, "->", handle(c))

def describe(point):
    match point:
        case (0, 0):
            return "the origin"
        case (x, 0):
            return f"on the x axis at {x}"
        case (0, y):
            return f"on the y axis at {y}"
        case (x, y) if x == y:
            return f"on the diagonal at {x}"
        case _:
            return "somewhere else"

for p in ((0, 0), (4, 0), (0, 7), (3, 3), (1, 2)):
    print(p, describe(p))

status = 404
match status:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case _:
        print("Other")
