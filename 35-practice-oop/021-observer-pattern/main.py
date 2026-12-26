class Button:
    def __init__(self):
        self.listeners = []

    def subscribe(self, fn):
        self.listeners.append(fn)

    def click(self):
        for fn in self.listeners:
            fn()

b = Button()
b.subscribe(lambda: print("saved"))
b.subscribe(lambda: print("logged click"))
b.click()
