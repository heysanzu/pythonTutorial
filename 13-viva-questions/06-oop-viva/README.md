# Viva: Object Oriented Programming

**Q1. What is OOP?**
A style of programming that organises code into objects that combine data and behaviour.

**Q2. What is a class?**
A blueprint for creating objects.

**Q3. What is an object?**
An instance of a class.

**Q4. What is a constructor?**
The `__init__` method, called automatically when an object is created.

**Q5. What is `self`?**
The reference to the current object.

**Q6. What is inheritance? Name its types.**
A child class acquiring the features of a parent class. Types: single, multiple, multilevel, hierarchical, hybrid.

**Q7. What is polymorphism?**
One interface, many forms: the same method name behaving differently in different classes.

**Q8. What is encapsulation?**
Bundling data and methods together and restricting direct access to internal details.

**Q9. What is abstraction?**
Showing only what is necessary and hiding implementation details.

**Q10. What is method overriding?**
A child class providing its own version of a method defined in the parent.

**Q11. Does Python support method overloading?**
Not in the traditional way. The last definition wins; use default arguments or `*args` instead.

**Q12. What is `super()`?**
A way to call methods of the parent class from the child.

**Q13. What is the difference between a class variable and an instance variable?**
A class variable is shared by all objects. An instance variable is unique to each object.

**Q14. Write a simple class.**
```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(self.name, self.marks)

Student("Ana", 90).show()
```
