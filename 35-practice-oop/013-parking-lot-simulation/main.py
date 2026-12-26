class ParkingLot:
    def __init__(self, capacity):
        self.capacity, self.cars, self.next_ticket = capacity, {}, 1

    def park(self, plate):
        if len(self.cars) >= self.capacity:
            return None
        ticket = self.next_ticket
        self.cars[ticket] = plate
        self.next_ticket += 1
        return ticket

    def leave(self, ticket):
        return self.cars.pop(ticket, None)

lot = ParkingLot(2)
print(lot.park("BR01A1"), lot.park("BR02B2"), lot.park("BR03C3"))
print(lot.leave(1), lot.park("BR03C3"))
