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

## Requirements

Python 3.10 or newer. Data science and machine learning topics need the libraries in `requirements.txt`.
