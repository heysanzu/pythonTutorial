import json
import sys
from pathlib import Path

FILE = Path("todos.json")

def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []

def save(todos):
    FILE.write_text(json.dumps(todos, indent=2), encoding="utf-8")

def show(todos):
    if not todos:
        print("Nothing to do.")
    for i, todo in enumerate(todos, start=1):
        mark = "x" if todo["done"] else " "
        print(f"{i}. [{mark}] {todo['title']}")

def main():
    if len(sys.argv) < 2:
        print("Usage: main.py add|list|done|remove [value]")
        return

    command, todos = sys.argv[1], load()

    try:
        if command == "add":
            todos.append({"title": " ".join(sys.argv[2:]), "done": False})
        elif command == "done":
            todos[int(sys.argv[2]) - 1]["done"] = True
        elif command == "remove":
            todos.pop(int(sys.argv[2]) - 1)
        elif command != "list":
            print("Unknown command")
            return
    except (IndexError, ValueError):
        print("Give a valid task number.")
        return

    save(todos)
    show(todos)

if __name__ == "__main__":
    main()
