class Employee:
    def __init__(self, name, base):
        self.name, self.base = name, base

    def salary(self):
        return self.base

class Developer(Employee):
    def __init__(self, name, base, overtime_hours):
        super().__init__(name, base)
        self.overtime_hours = overtime_hours

    def salary(self):
        return self.base + self.overtime_hours * 500

class Manager(Employee):
    def __init__(self, name, base, team_size):
        super().__init__(name, base)
        self.team_size = team_size

    def salary(self):
        return self.base * 1.2 + self.team_size * 1000

staff = [Employee("Ana", 30000), Developer("Raj", 45000, 10), Manager("Lee", 60000, 5)]
for person in staff:
    print(f"{type(person).__name__:<10}{person.name:<5}{person.salary():>10,.0f}")
print("payroll:", f"{sum(p.salary() for p in staff):,.0f}")
