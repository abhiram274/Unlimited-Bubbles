# Python Programming Fundamentals

> A beginner guide to Python core fundamentals, covering its installation, data types, operators, conditionals, loops, functions, module installation, error and file handling, basic object-oriented programming and common pitfalls.

## What is it?

**Python** is a high-level, general-purpose, **interpreted programming** language known for its clean, readable syntax and emphasis on code simplicity. Python source code (`.py`) is compiled behind the scenes into bytecode (`.pyc`) and executed directly by the Python Virtual Machine (PVM), allowing it to run across multiple platforms without manual compilation steps.

## Key Features of Python

- **Easy to read and write:** Uses indentation and a clean syntax similar to English that reduces development time and boosts productivity.
- **Cross-platform:** Runs seamlessly on Windows, macOS, and Linux as long as a Python interpreter is installed.
- **Multi-paradigm:** Supports object-oriented, procedural, and functional programming styles.
- **Dynamically typed:** Variable types are determined automatically at runtime, so you do not need to declare them explicitly.
- **Automatic memory management:** Includes built-in memory allocation and a garbage collector to handle unused objects automatically.
- **Rich standard library and ecosystem:** Follows a "batteries-included" philosophy with extensive built-in modules, plus thousands of third-party packages for web development, data science, and AI.

## Why does it matter?

Write clear, fast, maintainable code for everything from task automation and web apps to AI models. Prioritize readability and developer productivity over unnecessary technical complexity.

## Prerequisites

- Any basic computer: Running Windows, macOS, or Linux.
- Basic computer skills: Knowing how to manage files and use a terminal.

## Installation and Environment Setup

### Installing Python

We recommend using **Python 3.14.x**, or any stable and generally compatible version.
You can download them from the [official Python website](https://www.python.org/downloads)

Be sure to mark the **Add python.exe to PATH** checkbox

![Python installer showing the Add Python to PATH option](images/add-python-to-path.png)

### Choosing a Code Editor

A code editor is a specialized text-editing program designed specifically for writing and editing software source code. It improves productivity by offering helpful features like syntax highlighting, auto-completion, and real-time error detection.

We recommend installing [Visual Studio Code](https://code.visualstudio.com)

However, other options available are:

- [PyCharm](https://www.jetbrains.com/pycharm/)
- [Spyder](https://www.spyder-ide.org)
- [Sublime Text](https://www.sublimetext.com)

### Verifying the installation

If you are on **Windows** the associated keyword on the terminal is `python` or `py`, so open your terminal and write:

```powershell
python --version
```

or

```powershell
py --version
```

However if you are on **Linux** or **macOS**, the typical keyword will be `python3`:

```bash
python3 --version
```

It should return something like: `Python 3.14.11`

`'python' is not recognized as a command`. If the command is not recognized, Python may not have been added to your system's PATH. Check your installation settings before reinstalling it.

### Running your first Python Program

Python scripts end with the `.py` extension, so you can create a Python script named ``hello.py``.

Start coding this simple line of code:
```python

print("Hello World!")

```
And try running the script with this command (remember **Linux** and **macOS** use `python3`):
```bash

python hello.py

```
It should print: Hello World!

Congrats! You've written your first Python script

### Installing External Packages

Python comes with a **standard library**, which provides built-in modules for common tasks such as working with files, handling dates, performing mathematical operations, and more.

However, when you need functionality that Python does not provide by default, you can install third-party packages using `pip`, Python's package installer.

To **install a package**, open your terminal and run:
```python

python -m pip install package_name

```
For example, to install the **requests** package:
```python

python -m pip install requests

```
Once installed, you can import it into your scripts:
```python

import requests

```
Useful commands:
- python -m pip **list**: Lists installed packages.
- python -m pip **show** package_name: Displays information about a package.
- python -m pip **uninstall** package_name: Uninstalls a package.

## Key Ideas
### 1. Variables and Data Types
A **variable** is a named container that stores a value in memory. As Python is dynamically typed, you don't need to specify the data type of a variable before using it

#### Built-in Data Types
| Type | Size | Example | Use Case |
|:---  |:---  |:---     |:---
|`int`|24 bytes if `== 0`, 28 bytes min if `!= 0`|`age = 23`|Whole Numbers
|`float`|24 bytes|`currency = 45.3`|Decimal Numbers
|`bool`|28 bytes if `True`, 24 bytes if `False`|`running = True`|`True` or `False` statements
|`str`|41 bytes + 1 byte/char (ASCII)|`name = "Robert"`|Text
|`tuple`|40 bytes + 8 bytes per element (pointers only)|`grades = (4, 10, 5, 7)`|Immutable group of items
|`list`|56 bytes + 8 bytes/element (+ over-allocation)|`numbers = [1, 2, 3, 4, 1]`|Mutable group of items
|`dict`|64 bytes if empty (grows in hash-table jumps)|`properties = {"name": "Robert", "age": 23}`|Mutable `key: value` pairs
|`set`|216 bytes if empty (grows in hash-table jumps)|`countries = {"Germany", "Russia", "Singapore", "Argentina"}`|Mutable group of **unique** elements
|`range`|48 bytes|`indices = range(0, 10, 2) // range(start, end, step)`|Lazy sequence of integers
|`None` (`NoneType`)|16 bytes|`result = None`|Absence of value / null

---

### 2. Operators and Expressions

#### Common Operators and Expressions

- **Arithmetic:** `+`, `-`, `*`, `**`, `/`, `//`(integer division), `%` (modulo/remainder)
- **Comparison:** `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`/`is not` (mostly for `None`)
- **Membership:** `in`, `not in`
- **Logical:** `and`, `or`, `not`
- **Assignment:** `=`, `+=`, `-=`, `*=`, `**=`, `/=`, `//=`

> **Important:** `4 / 2` in Python performs **float division** and evaluates to `2.0`, not `2`. Use `4 // 2` if you want an `integer` result (`2`).

```python

3 + 5 == 8    # True
3 - 5 < 0     # True,  -2 < 0
3 * 5 != 15   # False, 15 == 15
3 / 5 <= 0.6  # True,  0.6 <= 0.6
3 // 5 == 0   # True
17 % 2 == 0   # False, 1 != 0

```

```python

[5, 6, 7] is not None   # True
"dog" in ["cat", "dog", "snake", "owl"] # True

a = 5
a += 2  # 7
a -= 10 # -3
a *= 2  # -6
a /= 2  # -3.0
a **= 2 # 9.0

```

---

### 3. Conditional statements
- if: Runs if condition1 is met
- else: Runs if all conditions fail
- elif: Runs if condition2 is met while condition1 fails

```python

score = 85

if score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")  #  <-- Expected Ouput
else:
    print("Grade: C")

```

---

### 4. Loops
#### `for`, `while`

- **`for` loop:** Best when you know how many times to repeat.
- **`while` loop:** Best when repeating until a condition becomes false.

```python

# for loop

for i in range(3):
    print("Step", i)    # Step 0
                        # Step 1
                        # Step 2

scores = [32, 76, 12]
for n in scores:
    print("Score:", n)  # Score: 32
                        # Score: 76
                        # Score: 12

# while loop

count = 3
while count > 0:
    print("Countdown:", count)  # Countdown: 3
    count -= 1                  # Countdown: 2
                                # Countdown: 1

```

---

### 5. Strings
A string in Python (`str`) is a **sequence of characters** (letters, numbers, spaces, or symbols) wrapped in single (`'...'`), double (`"..."`), or triple (`"""..."""`) quotes.

#### Quick examples

```python

greeting = "Hello, World!"
username = 'ana_26'
note = """First line
Second line"""

```

#### The basics to know

- **Length:** ``len(greeting)`` counts characters (including spaces)
- **Indexing:** ``greeting[0]`` returns `"H"` (0-based; `greeting[-1]` is the last character)
- **Concatenation:** `"Hello" + "Python"` joins strings together
- **f-strings:** `f"Hello, {username}"` drops variables straight into text

---

### 6. Lists
A list in Python (`list`) is an ordered, **mutable** collection of items (numbers, strings, other lists, or a mix) wrapped in square brackets (`[...]`) and separated by **commas**.
Mutable means you can change, add, remove or reorder items without building a brand new list

#### Quick examples

```python

fruits = ["apple", "pear", "grape"]
mixed = [1, "two", True, [3, 4]]
empty = []

```

#### The basics to know

- **Length:** ``len(fruits)`` returns how many items it has (``3``).
- **Indexing:** ``fruits[0]`` returns ``"apple"`` (0-based; ``fruits[-1]`` is the last item). Notice how strings are also **indexable**, however they are **immutable**
- **Add & remove:** ``fruits.append("kiwi")`` adds to the end; ``fruits.pop()`` removes the last item; `fruits.pop(i)` removes the element at the ``i-th`` position.; `fruits.extend(["watermelon", "peach"])` lets you join 2 lists.
- **Slicing:** ``fruits[0:2]`` (``list[start:end:step]``) returns a sublist with ``["apple", "pear"]``.

---

### 7. Tuples
A tuple in Python (`tuple`) is an ordered, **immutable** collection of items (numbers, strings, lists, or a mix) wrapped in parentheses (`(...)`) and separated by **commas**.
Immutable means once created, you cannot change, add, or remove items; making tuples ideal for fixed data and slightly faster than lists.

#### Quick examples

```python

coordinates = (10.5, 20.8)
mixed = (1, "two", True)
single = (42,)  # Note the trailing comma for a single-item tuple

```

#### The basics to know

- **Length:** ``len(coordinates)`` returns how many items it has (``2``).
- **Indexing:** ``coordinates[0]`` returns ``10.5`` (0-based; ``coordinates[-1]`` is the last item). Just like lists and strings, tuples are **indexable**.
- **Unpacking:** ``x, y = coordinates`` assigns ``10.5`` to ``x`` and ``20.8`` to ``y`` in one clean line.
- **Slicing:** ``mixed[0:2]`` (``tuple[start:end:step]``) returns a new sub-tuple with ``(1, "two")``.

---

### 8. Sets
A set in Python (`set`) is an **unordered**, **mutable** collection of **unique** items wrapped in curly braces (`{...}`) and separated by **commas**.
Because sets automatically drop duplicates and have no fixed order, they are great for membership checks and math-like set operations.

#### Quick examples

```python

tags = {"python", "coding", "python"}  # Duplicates are removed -> {"python", "coding"}
numbers = {1, 2, 3, 4}
empty = set()  # Note: {} creates an empty dictionary, not a set

```
#### The basics to know

- **Length:** ``len(tags)`` returns how many unique items it has (``2``).
- **No indexing:** ``tags[0]`` raises a ``TypeError`` because sets are **unordered** and not indexable.
- **Add & remove:** ``tags.add("data")`` adds an item; ``tags.discard("coding")`` removes an item safely without raising an error if it's missing.
- **Set operations:** ``{1, 2} | {2, 3}`` gives the union (``{1, 2, 3}``); ``{1, 2} & {2, 3}`` gives the intersection (``{2}``).

---

### 9. Dictionaries
A dictionary in Python (`dict`) is an ordered (by insertion), **mutable** collection of **key-value pairs** wrapped in curly braces (`{...}`) and separated by **commas**.
Instead of accessing items by position, you look up values using a unique, immutable **key** (like a string or number).

#### Quick examples

```python

user = {"name": "Ana", "age": 26, "active": True}
scores = {1: "Gold", 2: "Silver"}
empty = {}

```

#### The basics to know

- **Length:** ``len(user)`` returns how many key-value pairs it has (``3``).
- **Key lookup:** ``user["name"]`` returns ``"Ana"``; ``user.get("email", "N/A")`` safely returns ``"N/A"`` instead of crashing if the key doesn't exist.
- **Add, update & remove:** ``user["age"] = 27`` updates a value (or adds the key if new); ``user.pop("active")`` removes the key and returns its value; `user.update(scores)` joins both dictionaries
- **Inspection:** ``user.keys()``, ``user.values()``, and ``user.items()`` let you view or loop through keys, values, or both.

---

### 10. Functions
A function in Python (`def`) is a reusable block of code designed to perform a specific task when called.
Functions help organize code, avoid repetition, and break complex problems into smaller, readable pieces.

#### Quick examples

```python

def greet(name):
    return f"Hello, {name}!"

message = greet("Ana")  # "Hello, Ana!"

def log_status():
    print("System running...")  # Returns None implicitly

```

#### The basics to know

- **Definition vs. Call:** Use ``def function_name():`` to define it, and ``function_name()`` with parentheses to run it.
- **Return values:** ``return`` sends a result back to the caller and immediately exits the function; without ``return``, Python returns ``None``.
- **Scope:** Variables created inside a function are **local**, which means they only exist while the function runs and cannot be accessed outside.
- **Docstrings:** A triple-quoted string (``"""..."""``) right under ``def`` documents what the function does.

---

### 11. Function Arguments
Arguments are the values passed into a function when you call it, matching the **parameters** defined in the function's definition.
Python gives you several flexible ways to pass data depending on whether values are required, optional, or variable in number.

#### Quick examples

```python

# Positional, keyword, and default parameter

def create_user(username, role="viewer", active=True):
    return {"user": username, "role": role, "active": active}

create_user("ana_26")                         # Uses defaults
create_user("luis_99", active=False)          # Keyword argument

# Variable-length arguments (*args and **kwargs)

def summary(*scores, **details):
    return sum(scores), details

summary(10, 8, 9, subject="Math", term=1)     # (27, {'subject': 'Math', 'term': 1})

```

#### The basics to know

- **Positional arguments:** Matched by order (``func(a, b)`` assigns the first value to ``a`` and the second to ``b``).
- **Keyword arguments:** Matched by parameter name (``func(b=2, a=1)``), making calls clearer and independent of order.
- **Default parameters:** Defined with ``param=value``; they become optional when calling the function (must come **after** required parameters).
- **`*args` and `**kwargs`:** ``*args`` collects extra positional arguments into a **tuple**; ``**kwargs`` collects extra keyword arguments into a **dictionary**.

---

### 12. Lambda Functions
A **lambda function** in Python (`lambda`) is a small, anonymous (unnamed) function defined in a single line using the syntax `lambda arguments: expression`.
It automatically returns the result of that single expression, making it handy for quick, throwaway callbacks instead of writing a full `def` block.

#### Quick examples

```python

add = lambda a, b: a + b
add(3, 5)  # 8

users = [{"name": "Ana", "age": 26}, {"name": "Luis", "age": 21}]
by_age = sorted(users, key=lambda u: u["age"])

```

#### The basics to know

- **One expression only:** No statements, loops, or multiple lines. If you need complex logic, use `def`.
- **Common use cases:** Best passed directly into `sorted()`, `map()`, `filter()`, or event handlers; PEP 8 discourages assigning lambdas to variables when a normal `def` is clearer.
- **Closures & late binding:** Lambdas capture variables from enclosing scopes by reference, so lambdas created inside a loop can all end up using the loop's final value unless bound (e.g., `x=x`).

---

### 13. Exception Handling
**Exception handling** in Python (`try`/`except`) lets you catch and manage runtime errors instead of letting your program crash.
When risky code raises an exception (like dividing by zero or missing a file), Python jumps to the matching `except` block so you can recover, log the issue, or clean up resources.

#### Quick examples

```python

try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ValueError:
    print("That is not a valid integer.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print(f"Result: {result}")  # Runs only if no exception occurred
finally:
    print("Execution finished.")  # Always runs, error or not

```

#### The basics to know

- **Catch specific exceptions:** Always target specific errors (e.g., `KeyError`, `ValueError`) rather than a bare `except:`, which can hide bugs.
- **`else` & `finally`:** `else` runs only when `try` succeeds without errors; `finally` always runs, making it ideal for cleanup tasks.
- **Raising exceptions:** Use `raise ValueError("Invalid age")` to trigger an error intentionally when a condition is violated.
- **Inspecting the error:** Use `except Exception as e:` to access the error message or details via `e`.

---

### 14. File Handling
**File handling** in Python (`open()`) allows you to read from and write to files on disk (such as `.txt`, `.csv`, or `.json` files).
Using the `with` statement (**context manager**) is the standard best practice because it automatically closes the file once the block finishes, even if an error occurs.

#### Quick examples

```python

# Writing to a file (overwrites existing content)

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")

# Reading from a file

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()  # Reads the entire file as a single string

```

#### The basics to know

- **Common file modes:** `"r"` reads (default), `"w"` writes (creates or overwrites), `"a"` appends to the end, and `"x"` creates a new file (fails if it already exists). Add `"b"` (e.g., `"rb"`) for binary files like images.
- **Reading line by line:** Loop directly over the file object (`for line in file:`) to read large files without loading everything into memory at once.
- **Encoding:** Always pass `encoding="utf-8"` when working with text files to prevent character encoding bugs across different operating systems.
- **Modern paths:** For handling file paths cleanly across Windows, macOS, and Linux, pair `open()` with Python's built-in `pathlib.Path`.

---

### 15. Basic Object-Oriented Programming (OOP)
**Object-Oriented Programming (OOP)** is a way of structuring code by bundling related **data** (attributes) and **behavior** (methods) into reusable blueprints called **classes**.
An **object** (or instance) is a concrete item created from a class, like building actual houses (`my_house`, `your_house`) from a single architectural blueprint (`House`).

#### Quick examples

```python

class User:
    # Constructor: runs automatically when creating a new object
    def __init__(self, username, role="member"):
        self.username = username  # Instance attribute
        self.role = role

    # Method: a function belonging to the class
    def greet(self):
        return f"Hi, I'm {self.username} ({self.role})"

ana = User("ana_26", role="admin")
luis = User("luis_99")

ana.greet()   # "Hi, I'm ana_26 (admin)"
luis.role     # "member"

```

#### The basics to know

- **`class` vs. Object:** A `class` defines the structure; calling `User(...)` creates a distinct **instance** with its own independent attribute values.
- **`__init__` and `self`:** `__init__` initializes a new object's state; `self` refers to the specific instance calling the method and must be the first parameter of instance methods.
- **Attributes vs. Methods:** **Attributes** store data (`ana.username`), while **methods** are functions attached to the object that act on that data (`ana.greet()`).
- **Inheritance:** A child class can inherit attributes and methods from a parent class (`class Admin(User):`) to reuse and extend existing behavior without rewriting code.

---
### 16. Modules and Packages
**Modules** and **packages** are how Python lets you organize code across multiple files instead of dumping everything into one giant script.
A **module** is a single `.py` file containing functions, classes, or variables, while a **package** is a folder of related modules (typically with an `__init__.py` file, or as a namespace package in modern Python) that you import with dot notation.

#### Quick examples

```python

# Directory layout:

# shop/

#   __init__.py

#   pricing.py   -> defines apply_discount(price, pct)

import math
from pathlib import Path
from shop.pricing import apply_discount as discount

radius = 5
area = math.pi * radius**2
final_price = discount(100, 15)

```

#### The basics to know

- **Importing styles:** `import math` keeps the namespace clear (`math.sqrt(9)`); `from math import sqrt` brings a name directly into scope; `as` creates an alias.
- **Standard library vs. third-party:** Python ships with built-in modules (`math`, `json`, `pathlib`); external packages are installed into a virtual environment with `pip` (or `uv`).
- **Execution guard:** Put runnable test code inside `if __name__ == "__main__":` so importing a module doesn't accidentally execute its scripts.
- **Avoid circular imports & `*`:** Skip `from module import *` (it pollutes namespaces and hides origins), and keep shared helpers cleanly separated to avoid import loops.


## Example
```python

from statistics import mean

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return mean(self.grades)

students = [
    Student("Alice", [8, 9, 10]),
    Student("Bob", [4, 5, 3]),
    Student("Charlie", [7, 8, 9]),
    Student("David", [])
]

get_status = lambda grade: "Passed" if grade >= 5 else "Failed"

for student in students:
    try:
        average = student.average()
        print(f"{student.name}: {average} - {get_status(average)}")
    except ValueError:
        print(f"{student.name}: No grades available.")

```
#### Expected output:
```

Alice: 9 - Passed
Bob: 4 - Failed
Charlie: 8 - Passed
David: No grades available.

```
## Common mistakes and best practices
- Using `=` instead of `==` in comparisons: Use `==` to **compare** values and `=` to **assign** them.
- Forgetting **indentation**: Maintain consistent indentation (4 spaces per level).
- Using inconsistent naming conventions: **Use snake_case** (lowercase words separated by underscores) for variable and function names, such as ``student_name`` or ``calculate_average``.
- Using unclear **variable names**: Choose descriptive names such as `student_name` instead of `x`.
- Repeating the same code: Create **functions** to reuse code.
- **Modifying** a list while iterating over it: Iterate over a **copy** or build a **new list**.
- Accessing dictionary keys that might **not exist**: Use `.get()` when a key may be missing.
- Catching every exception: Catch **specific** exceptions instead of using a bare `except`.
- Confusing `is` and `==`: Use `==` for value comparisons and `is` for identity checks.
- Using mutable **default** arguments: Use `None` and create the mutable object **inside** the function.
- Writing unnecessarily complex expressions: Prioritize **readability** over clever shortcuts.
- Importing more than necessary: Import only what you need when it improves **clarity**.
- Forgetting to **close** files: Use `with` statements to manage resources automatically.
- Hardcoding values everywhere: Store reusable values in variables or constants.
- Writing excessively long functions: Keep functions focused on a single responsibility.

## Practical Exercises
### Beginner
1. Basic Calculator: Ask the user for two numbers and display their sum, subtraction, multiplication and division.
2. Even or Odd: Ask for an integer and determine whether it is even or odd.
3. Temperature Converter: Convert a temperature from Celsius to Fahrenheit and vice versa.
4. Number Guessing Game: Generate a random number and let the user guess it using a while loop.
5. Multiplication Table: Ask for a number and print its multiplication table using a for loop.
6. String Analyzer: Ask for a sentence and display its length, number of words and uppercase version.
### Intermediate
7. List Statistics: Given a list of numbers, calculate the minimum, maximum, sum and average.
8. Remove Duplicates: Remove duplicate elements from a list while preserving their original order.
9. Word Frequency Counter: Count how many times each word appears in a sentence using a dictionary.
10. Student Grades: Store students and their grades in a dictionary and classify them as passed or failed.
11. Function Calculator: Create separate functions for basic arithmetic operations and handle invalid operations and division by zero.
12. Lambda Sorting: Sort a list of dictionaries containing names and ages using a lambda function.
13. Set Operations: Given two sets of numbers, display their union, intersection and difference.
14. Tuple Records: Store information about several products using tuples and calculate their total price.
### Advanced
15. Bank Account: Create a BankAccount class with deposit, withdrawal and balance-checking methods.
16. Inheritance: Create a base Animal class and extend it with different animal classes that implement their own methods.
17. Contact Book: Build a contact manager using dictionaries, functions and exception handling.
18. Module Creation: Create your own module containing mathematical functions and import it into another Python file.
19. Package Creation: Organize several modules into a package and use their functions from a separate script.
20. Quiz Game: Create a quiz with multiple-choice questions, score tracking, input validation and a final result.

Note: Try to solve the exercises independently before looking for solutions. Focus on writing readable, reusable code and applying the concepts covered in this guide.

## Limitations
- **Slower execution speed:** Python is generally slower than compiled languages such as C or C++, especially in computationally intensive applications.
- **High memory consumption:** Python objects have additional memory overhead, which can become problematic when handling large datasets.
- **Dynamic typing:** Types are checked at runtime rather than being strictly enforced during compilation. This can make certain errors harder to detect before execution, especially in large projects.
- **Not ideal for low-level programming:** Python provides limited direct control over hardware and memory compared with languages such as C or Rust.
- **Dependency management:** Projects can become difficult to maintain when they rely on many external packages with different versions or compatibility requirements.
- **Packaging and distribution:** Distributing Python applications as standalone executables can require additional tools and configuration, and the resulting files may be relatively large.

## Further Learning
For more information, check the official [Python documentation](https://docs.python.org/3/)

## Metadata

- **Category:** Programming
- **Audience:** Beginner
- **Relevant language or technology:** Python
- **Version/context:** Python 3.14.11
- **Last checked:** 2026-12-30
