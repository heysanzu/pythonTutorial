# UML Class Diagrams

A class diagram shows classes, their data, their methods and how they relate. Draw it before you write the code.

```mermaid
classDiagram
    class Person {
        +str name
        +int age
        +introduce() str
    }
    class Student {
        +str roll_no
        +list marks
        +average() float
    }
    class Teacher {
        +str subject
        +teach() str
    }
    Person <|-- Student
    Person <|-- Teacher
    Student "many" --> "1" Teacher : taught by
```

## Reading the diagram
- `+` marks a public member and `-` a private one.
- A line ending in a hollow triangle is inheritance (is a).
- A plain arrow is an association (uses).
- A filled diamond is composition (owns, same lifetime).
- A hollow diamond is aggregation (has, separate lifetime).

## From diagram to code
Each box becomes a class, each arrow with a triangle becomes inheritance, and each line becomes an attribute that references the other class.
