from dataclasses import dataclass

@dataclass
class Task:
    title: str
    done: bool = False

class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        self.tasks.append(Task(title))

    def complete(self, title):
        for task in self.tasks:
            if task.title == title:
                task.done = True
                return True
        return False

    def pending(self):
        return [t.title for t in self.tasks if not t.done]

todo = TodoList()
for title in ("Read chapter 3", "Solve 5 problems", "Push code"):
    todo.add(title)
todo.complete("Solve 5 problems")
print(todo.pending())
print(todo.tasks[1])
