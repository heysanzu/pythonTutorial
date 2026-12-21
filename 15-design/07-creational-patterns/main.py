import copy

class Pizza:
    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings

    def __repr__(self):
        return f"Pizza({self.size}, {self.toppings})"

class PizzaBuilder:
    def __init__(self):
        self._size = "medium"
        self._toppings = []

    def size(self, value):
        self._size = value
        return self

    def topping(self, value):
        self._toppings.append(value)
        return self

    def build(self):
        return Pizza(self._size, self._toppings)

pizza = PizzaBuilder().size("large").topping("cheese").topping("olives").build()
print(pizza)

clone = copy.deepcopy(pizza)
clone.toppings.append("corn")
print(pizza, clone)
