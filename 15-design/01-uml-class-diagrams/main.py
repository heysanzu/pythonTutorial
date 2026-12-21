class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I am {self.name}, {self.age} years old"

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        return f"{self.name} teaches {self.subject}"

class Student(Person):
    def __init__(self, name, age, roll_no, teacher):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.marks = []
        self.teacher = teacher

    def average(self):
        return sum(self.marks) / len(self.marks)

teacher = Teacher("Mr. Rao", 45, "Python")
student = Student("Ana", 20, "BCA-17", teacher)
student.marks += [88, 92, 79]

print(student.introduce())
print(teacher.teach())
print(round(student.average(), 1), "taught by", student.teacher.name)
