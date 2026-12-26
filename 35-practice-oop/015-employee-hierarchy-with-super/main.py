class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary

    def bonus(self):
        return self.salary * 0.05

class Manager(Employee):
    def __init__(self, name, salary, reports):
        super().__init__(name, salary)
        self.reports = reports

    def bonus(self):
        return super().bonus() + 1000 * len(self.reports)

staff = [Employee("Ana", 40000), Manager("Raj", 70000, ["Ana", "Lee"])]
for s in staff:
    print(s.name, s.bonus())
