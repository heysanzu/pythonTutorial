# OOP Interview Questions

### Q1. What are the four pillars of OOP?
Encapsulation, abstraction, inheritance, polymorphism.

### Q2. What is the difference between a class and an object?
A class is the blueprint. An object is one instance built from it.

### Q3. What is `self`?
The reference to the current instance, passed automatically as the first parameter of instance methods.

### Q4. `__init__` vs `__new__`?
`__new__` creates the object, `__init__` initialises it. You rarely override `__new__` (singletons and immutable types are the main cases).

### Q5. Class attribute vs instance attribute?
A class attribute is shared by all instances. An instance attribute belongs to one object and is set on `self`.

### Q6. Explain `@staticmethod`, `@classmethod` and instance methods.
Instance methods get `self`. Class methods get `cls` and often work as alternative constructors. Static methods get neither and are just functions grouped in the class.

### Q7. How does Python do encapsulation?
By convention: `_name` means internal, `__name` triggers name mangling. Nothing is truly private. Use `@property` for controlled access.

### Q8. What is method resolution order (MRO)?
The order Python searches classes for a method, computed with C3 linearisation. Inspect it with `ClassName.__mro__`.

### Q9. What is multiple inheritance and the diamond problem?
A class can inherit from several parents. When two parents share a base, MRO decides which method runs, and `super()` follows it.

### Q10. What is polymorphism?
Different classes respond to the same method name in their own way, so one piece of code works with many types (duck typing).

### Q11. What is an abstract class?
A class using `ABC` with `@abstractmethod` that cannot be instantiated until subclasses implement those methods.

### Q12. What are dunder methods?
Special methods like `__str__`, `__len__`, `__add__`, `__eq__` that let objects work with built-in functions and operators.

### Q13. What is the difference between `__str__` and `__repr__`?
`__str__` is readable output for users. `__repr__` is for developers and ideally shows how to rebuild the object.

### Q14. Composition vs inheritance?
Inheritance models "is a". Composition models "has a" and is more flexible. Prefer composition when the relationship is not truly "is a".
