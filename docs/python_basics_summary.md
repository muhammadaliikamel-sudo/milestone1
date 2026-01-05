
# 📘 Python Basics Summary

## 1️⃣ What is Python?

Python is a high-level, interpreted programming language known for its simplicity and readability.
It is widely used in web development, data science, artificial intelligence, automation, and backend systems.

Python focuses on:

* Clean syntax
* Developer productivity
* Readable and maintainable code

---

## 2️⃣ Variables and Data Types

Variables are used to store data values in memory.

Common data types in Python:

* `int` → Integer numbers
* `float` → Decimal numbers
* `str` → Text
* `bool` → True / False

Example:

```python
age: int = 25
name: str = "Muhammed"
is_active: bool = True
```

Using type hints improves code readability and helps catch errors early.

---

## 3️⃣ Control Flow

Control flow allows the program to make decisions and repeat actions.

### Conditional Statements

Used to execute code based on conditions:

```python
if age >= 18:
    print("Adult")
else:
    print("Minor")
```

### Loops

Used to repeat actions:

* `for` loop → iterate over collections
* `while` loop → repeat until a condition is false

---

## 4️⃣ Data Structures

Data structures are used to store and organize data efficiently.

### Lists

Ordered collections of items:

```python
numbers = [1, 2, 3, 4]
```

### Dictionaries

Key-value pairs:

```python
user = {"name": "Ali", "age": 25}
```

Lists are useful for sequences, while dictionaries are ideal for mapping relationships.

---

## 5️⃣ Functions

Functions allow code reuse and better organization.

Example:

```python
def greet(name: str) -> str:
    return f"Hello {name}"
```

Benefits of functions:

* Reusability
* Readability
* Easier testing and debugging

---

## 6️⃣ Object-Oriented Programming (OOP)

OOP is a programming paradigm based on objects and classes.

A class defines:

* Attributes (data)
* Methods (behavior)

Example:

```python
class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
```

OOP helps in building scalable and maintainable systems, especially in backend applications.

---

## 7️⃣ Clean Code Practices

During this milestone, the following clean code practices were applied:

* Clear naming conventions
* Type hints for variables and functions
* Docstrings for documentation
* Modular code structure
* Separation of concerns

These practices make the code easier to read, maintain, and extend.

---

## ✅ Conclusion

This milestone focused on building a strong Python foundation with clean coding principles.
These fundamentals are essential for developing backend services and AI systems such as Retrieval-Augmented Generation (RAG) applications.

---



