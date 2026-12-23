# Python Tutorial: Zero to Hero

A step by step Python course from the first `print()` to machine learning.
Every topic has its own folder with two files:

- `README.md` explains the concept
- `main.py` has runnable code with the key ideas demonstrated

Author: [@heysanzu](https://github.com/heysanzu)
Website: https://heysanzu.github.io/pythonTutorial/ (includes an in-browser Python IDE)

## How to use

```
git clone https://github.com/heysanzu/pythonTutorial.git
cd pythonTutorial
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd 01-basics/01-hello-world
python main.py
```

Go in order. Read the README, run the code, change it, break it, fix it.
New practice programs are added to `11-practice/` every day.

## Course map

This list is generated automatically by `scripts/build_manifest.py`.


### 01 Basics

1. [Hello World](01-basics/01-hello-world)
2. [Variables and Data Types](01-basics/02-variables-data-types)
3. [Input and Output](01-basics/03-input-output)
4. [Operators](01-basics/04-operators)
5. [Strings](01-basics/05-strings)
6. [Conditionals](01-basics/06-conditionals)
7. [Loops](01-basics/07-loops)

### 02 Data Structures

1. [Lists](02-data-structures/01-lists)
2. [Tuples](02-data-structures/02-tuples)
3. [Sets](02-data-structures/03-sets)
4. [Dictionaries](02-data-structures/04-dictionaries)
5. [Comprehensions](02-data-structures/05-comprehensions)
6. [The collections Module](02-data-structures/06-collections-module)

### 03 Functions

1. [Functions](03-functions/01-functions)
2. [Lambda, map, filter, sorted](03-functions/02-lambda-map-filter)
3. [Scope, Closures and Recursion](03-functions/03-scope-recursion)

### 04 OOP

1. [Classes and Objects](04-oop/01-classes-objects)
2. [Inheritance and Polymorphism](04-oop/02-inheritance)
3. [Dunder (Magic) Methods](04-oop/03-dunder-methods)

### 05 Intermediate

1. [File Handling](05-intermediate/01-file-handling)
2. [Exception Handling](05-intermediate/02-exceptions)
3. [Modules and Packages](05-intermediate/03-modules-packages)
4. [Iterators and Generators](05-intermediate/04-iterators-generators)
5. [Decorators](05-intermediate/05-decorators)
6. [Regular Expressions](05-intermediate/06-regex)
7. [Datetime and JSON](05-intermediate/07-datetime-json)
8. [os, sys and argparse](05-intermediate/08-os-sys-argparse)
9. [Logging](05-intermediate/09-logging)
10. [CSV Files](05-intermediate/10-csv-files)
11. [SQLite Database](05-intermediate/11-sqlite-database)

### 06 Advanced

1. [Context Managers](06-advanced/01-context-managers)
2. [Type Hints](06-advanced/02-type-hints)
3. [Concurrency: Threads and Asyncio](06-advanced/03-threading-asyncio)
4. [Testing](06-advanced/04-testing)
5. [Multiprocessing](06-advanced/05-multiprocessing)
6. [Design Patterns](06-advanced/06-design-patterns)
7. [Profiling and Optimization](06-advanced/07-profiling-optimization)

### 07 Data Science

1. [NumPy](07-data-science/01-numpy)
2. [Pandas](07-data-science/02-pandas)
3. [Matplotlib](07-data-science/03-matplotlib)
4. [Data Cleaning and EDA](07-data-science/04-data-cleaning-eda)

### 08 Machine Learning

1. [Introduction to Machine Learning](08-machine-learning/01-ml-intro)
2. [Linear Regression](08-machine-learning/02-linear-regression)
3. [Classification](08-machine-learning/03-classification)
4. [Clustering (Unsupervised Learning)](08-machine-learning/04-clustering)
5. [Model Evaluation](08-machine-learning/05-model-evaluation)
6. [Neural Network from Scratch](08-machine-learning/06-neural-network)
7. [Feature Engineering](08-machine-learning/07-feature-engineering)
8. [Text Classification (NLP Basics)](08-machine-learning/08-text-classification)
9. [PCA: Dimensionality Reduction](08-machine-learning/09-pca-dimensionality-reduction)
10. [Saving and Loading Models](08-machine-learning/10-saving-models)

### 09 Projects

1. [Project: To-Do CLI](09-projects/01-todo-cli)
2. [Project: Number Guessing Game](09-projects/02-number-guessing-game)
3. [Project: Password Generator](09-projects/03-password-generator)
4. [Project: Tic-Tac-Toe](09-projects/04-tic-tac-toe)
5. [Project: Expense Tracker](09-projects/05-expense-tracker)
6. [Project: Quiz Game](09-projects/06-quiz-game)

### 10 Algorithms

1. [Binary Search](10-algorithms/01-binary-search)
2. [Linked List](10-algorithms/02-linked-list)
3. [Stack and Queue](10-algorithms/03-stack-and-queue)
4. [Graph Traversal: BFS and DFS](10-algorithms/04-graph-traversal)
5. [Dynamic Programming](10-algorithms/05-dynamic-programming)
6. [Backtracking](10-algorithms/06-backtracking)

### 11 Practice Programs

1. [Even or Odd](11-practice/001-even-or-odd)
2. [Factorial](11-practice/002-factorial)
3. [Fibonacci Series](11-practice/003-fibonacci-series)
4. [Prime Number Check](11-practice/004-prime-number-check)
5. [Palindrome Check](11-practice/005-palindrome-check)
6. [Armstrong Number](11-practice/006-armstrong-number)
7. [Reverse a Number](11-practice/007-reverse-a-number)
8. [GCD and LCM](11-practice/008-gcd-and-lcm)
9. [Leap Year](11-practice/009-leap-year)
10. [Temperature Converter](11-practice/010-temperature-converter)
11. [Simple Calculator](11-practice/011-simple-calculator)
12. [Sum of Digits](11-practice/012-sum-of-digits)
13. [Count Vowels](11-practice/013-count-vowels)
14. [Largest of Three Numbers](11-practice/014-largest-of-three)
15. [Multiplication Table](11-practice/015-multiplication-table)
16. [Right Triangle Pattern](11-practice/016-right-triangle-pattern)
17. [Pyramid Pattern](11-practice/017-pyramid-pattern)
18. [Swap Two Numbers](11-practice/018-swap-two-numbers)
19. [Anagram Check](11-practice/019-anagram-check)
20. [Remove Duplicates](11-practice/020-remove-duplicates)
21. [Second Largest Number](11-practice/021-second-largest)
22. [Merge Two Sorted Lists](11-practice/022-merge-sorted-lists)
23. [Matrix Addition](11-practice/023-matrix-addition)
24. [Matrix Transpose](11-practice/024-matrix-transpose)
25. [Word Frequency](11-practice/025-word-frequency)
26. [Caesar Cipher](11-practice/026-caesar-cipher)
27. [Binary to Decimal](11-practice/027-binary-to-decimal)
28. [Decimal to Binary](11-practice/028-decimal-to-binary)
29. [Perfect Number](11-practice/029-perfect-number)
30. [Collatz Sequence](11-practice/030-collatz-sequence)
31. [FizzBuzz](11-practice/031-fizzbuzz)
32. [Rock Paper Scissors](11-practice/032-rock-paper-scissors)
33. [Roman Numerals](11-practice/033-roman-numerals)
34. [Bank Account Simulation](11-practice/034-bank-account-simulation)
35. [Student Grade Calculator](11-practice/035-grade-calculator)
36. [Pascal's Triangle](11-practice/036-pascals-triangle)
37. [Sieve of Eratosthenes](11-practice/037-sieve-of-eratosthenes)
38. [Tower of Hanoi](11-practice/038-tower-of-hanoi)
39. [Number to Words](11-practice/039-number-to-words)
40. [BMI Calculator](11-practice/040-bmi-calculator)

### 12 Interview Questions

1. [Python Basics Interview Questions](12-interview-questions/01-python-basics)
2. [Data Types and Structures Interview Questions](12-interview-questions/02-data-types-and-structures)
3. [Functions and Scope Interview Questions](12-interview-questions/03-functions-and-scope)
4. [OOP Interview Questions](12-interview-questions/04-oop)
5. [Exceptions and File Handling Interview Questions](12-interview-questions/05-exceptions-and-files)
6. [Iterators, Generators and Decorators Interview Questions](12-interview-questions/06-iterators-generators-decorators)
7. [Memory, GIL and Performance Interview Questions](12-interview-questions/07-memory-gil-and-performance)
8. [Coding Round Problems with Solutions](12-interview-questions/08-coding-round-problems)
9. [NumPy and Pandas Interview Questions](12-interview-questions/09-numpy-and-pandas)
10. [Machine Learning Interview Questions](12-interview-questions/10-machine-learning)
11. [SQL and Database Basics Interview Questions](12-interview-questions/11-sql-and-database-basics)
12. [HR and Behavioural Questions for Freshers](12-interview-questions/12-hr-and-behavioural-questions)

### 13 Viva Questions

1. [Viva: Introduction to Python](13-viva-questions/01-python-introduction)
2. [Viva: Variables, Data Types and Operators](13-viva-questions/02-variables-and-operators)
3. [Viva: Conditionals and Loops](13-viva-questions/03-control-flow-and-loops)
4. [Viva: Strings, Lists, Tuples, Sets and Dictionaries](13-viva-questions/04-strings-and-collections)
5. [Viva: Functions and Modules](13-viva-questions/05-functions-and-modules)
6. [Viva: Object Oriented Programming](13-viva-questions/06-oop-viva)
7. [Viva: File Handling and Exceptions](13-viva-questions/07-files-and-exceptions)
8. [Viva: NumPy, Pandas and Matplotlib](13-viva-questions/08-numpy-pandas-matplotlib)
9. [Viva: Machine Learning](13-viva-questions/09-machine-learning-viva)
10. [Viva: Explaining Your Project](13-viva-questions/10-project-viva)

### 14 Flowcharts

1. [Flowchart Symbols](14-flowcharts/01-flowchart-symbols)
2. [If-Else Structure](14-flowcharts/02-if-else-structure)
3. [Loop Structures](14-flowcharts/03-loop-structures)
4. [Even or Odd](14-flowcharts/04-even-or-odd)
5. [Largest of Three Numbers](14-flowcharts/05-largest-of-three)
6. [Factorial of a Number](14-flowcharts/06-factorial)
7. [Fibonacci Series](14-flowcharts/07-fibonacci-series)
8. [Prime Number Check](14-flowcharts/08-prime-number)
9. [Palindrome Check](14-flowcharts/09-palindrome)
10. [Leap Year](14-flowcharts/10-leap-year)
11. [Grade Calculator](14-flowcharts/11-grade-calculator)
12. [ATM Withdrawal](14-flowcharts/12-atm-withdrawal)
13. [Login System with Three Attempts](14-flowcharts/13-login-system)
14. [Number Guessing Game](14-flowcharts/14-number-guessing-game)
15. [Binary Search](14-flowcharts/15-binary-search)
16. [Linear Search](14-flowcharts/16-linear-search)
17. [Bubble Sort](14-flowcharts/17-bubble-sort)
18. [Simple Calculator](14-flowcharts/18-simple-calculator)
19. [Temperature Converter](14-flowcharts/19-temperature-converter)
20. [Sum of Digits](14-flowcharts/20-sum-of-digits)
21. [GCD (Euclid's Algorithm)](14-flowcharts/21-gcd)
22. [Armstrong Number](14-flowcharts/22-armstrong-number)
23. [FizzBuzz](14-flowcharts/23-fizzbuzz)
24. [Password Validator](14-flowcharts/24-password-validator)
25. [Student Result System](14-flowcharts/25-student-result-system)

### 15 Software Design

1. [UML Class Diagrams](15-design/01-uml-class-diagrams)
2. [Sequence Diagrams](15-design/02-sequence-diagrams)
3. [ER Diagrams and Database Design](15-design/03-er-diagrams-and-database-design)
4. [Use Cases and Requirements](15-design/04-use-cases-and-requirements)
5. [SOLID Principles](15-design/05-solid-principles)
6. [DRY, KISS and YAGNI](15-design/06-dry-kiss-yagni)
7. [Creational Patterns: Builder and Prototype](15-design/07-creational-patterns)
8. [Structural Patterns: Adapter, Facade and Proxy](15-design/08-structural-patterns)
9. [Behavioural Patterns: Command and State](15-design/09-behavioural-patterns)
10. [State Machines](15-design/10-state-machines)
11. [Clean Code and Naming](15-design/11-clean-code-and-naming)
12. [Project Structure](15-design/12-project-structure)
13. [REST API Design](15-design/13-rest-api-design)
14. [System Design Basics](15-design/14-system-design-basics)
15. [Data Flow Diagrams (DFD)](15-design/15-data-flow-diagrams)
16. [MVC Architecture](15-design/16-mvc-architecture)

### 16 Cheat Sheets

1. [Python Syntax Cheat Sheet](16-cheat-sheets/01-python-syntax)
2. [Python Strings Cheat Sheet](16-cheat-sheets/02-strings)
3. [Lists and Tuples Cheat Sheet](16-cheat-sheets/03-lists-and-tuples)
4. [Dictionaries and Sets Cheat Sheet](16-cheat-sheets/04-dictionaries-and-sets)
5. [Loops and Comprehensions Cheat Sheet](16-cheat-sheets/05-loops-and-comprehensions)
6. [Functions and Lambda Cheat Sheet](16-cheat-sheets/06-functions-and-lambda)
7. [Classes and OOP Cheat Sheet](16-cheat-sheets/07-classes-and-oop)
8. [Files and Exceptions Cheat Sheet](16-cheat-sheets/08-files-and-exceptions)
9. [Standard Library Cheat Sheet](16-cheat-sheets/09-standard-library)
10. [Regular Expressions Cheat Sheet](16-cheat-sheets/10-regex)
11. [NumPy Cheat Sheet](16-cheat-sheets/11-numpy)
12. [Pandas Cheat Sheet](16-cheat-sheets/12-pandas)
13. [Matplotlib Cheat Sheet](16-cheat-sheets/13-matplotlib)
14. [scikit-learn Cheat Sheet](16-cheat-sheets/14-scikit-learn)
15. [Git and Terminal Cheat Sheet](16-cheat-sheets/15-git-and-terminal)
16. [Big O and Algorithms Cheat Sheet](16-cheat-sheets/16-big-o-and-algorithms)
17. [Built-in Functions Cheat Sheet](16-cheat-sheets/17-built-in-functions)

## Requirements

Python 3.10 or newer. Data science and machine learning topics need the libraries in `requirements.txt`.
