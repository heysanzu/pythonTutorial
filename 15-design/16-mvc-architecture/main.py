class Model:
    def __init__(self):
        self.todos = []

    def add(self, title):
        self.todos.append({"title": title, "done": False})

    def complete(self, index):
        self.todos[index]["done"] = True

class View:
    def show(self, todos):
        for i, todo in enumerate(todos, start=1):
            mark = "x" if todo["done"] else " "
            print(f"{i}. [{mark}] {todo['title']}")

class Controller:
    def __init__(self, model, view):
        self.model, self.view = model, view

    def add(self, title):
        self.model.add(title)
        self.view.show(self.model.todos)

    def complete(self, number):
        self.model.complete(number - 1)
        self.view.show(self.model.todos)

app = Controller(Model(), View())
app.add("Learn Python")
app.add("Build a project")
app.complete(1)
