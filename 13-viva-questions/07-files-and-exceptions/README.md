# Viva: File Handling and Exceptions

**Q1. What is file handling?**
Reading from and writing to files stored on disk.

**Q2. How do you open a file?**
`open("data.txt", "r")`, or better `with open("data.txt") as f:`.

**Q3. What are the file modes?**
`r` read, `w` write, `a` append, `r+` read and write, `b` for binary.

**Q4. Why use `with`?**
It closes the file automatically, even if an error occurs.

**Q5. What is the difference between `w` and `a` modes?**
`w` erases the file first. `a` adds to the end.

**Q6. Name the read methods.**
`read()`, `readline()`, `readlines()`.

**Q7. What is an exception?**
An error that happens while the program runs and stops it unless handled.

**Q8. Name some built-in exceptions.**
`ZeroDivisionError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, `FileNotFoundError`.

**Q9. How do you handle exceptions?**
With `try` and `except`.

**Q10. What is the use of `finally`?**
It always runs, so it is used for cleanup.

**Q11. What does `raise` do?**
Triggers an exception on purpose.

**Q12. What is the difference between a syntax error and an exception?**
A syntax error is found before the program runs. An exception happens during execution.

**Q13. What is a custom exception?**
A class you create by inheriting from `Exception`.
