class Order:
    ALLOWED = {
        "created": {"paid", "cancelled"},
        "paid": {"shipped", "refunded"},
        "shipped": {"delivered"},
        "delivered": set(),
        "cancelled": set(),
        "refunded": set(),
    }

    def __init__(self):
        self.state = "created"

    def move_to(self, new_state):
        if new_state not in self.ALLOWED[self.state]:
            raise ValueError(f"cannot go from {self.state} to {new_state}")
        self.state = new_state

order = Order()
for step in ("paid", "shipped", "delivered"):
    order.move_to(step)
    print("now", order.state)

try:
    Order().move_to("shipped")
except ValueError as error:
    print("rejected:", error)
