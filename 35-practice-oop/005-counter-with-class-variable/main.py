class Widget:
    count = 0

    def __init__(self, name):
        self.name = name
        Widget.count += 1

for n in ("a", "b", "c"):
    Widget(n)
print(Widget.count)
