# Lecture 8: Object-Oriented Programming
- - -

## Overview

- Object-Oriented Programming
- Classes
- `raise`
- Decorators
- Connecting to Previous Work in this Course
- Class Methods
- Static Methods
- Inheritance
- Inheritance and Exceptions
- Operator Overloading
- Summing Up

## Object-Oriented Programming
- - -

There are different paradigms of programming.

Up to now, you’ve mostly programmed **procedurally**: step-by-step with functions.

**Object-oriented programming (OOP)** is another paradigm that can help structure code, especially as programs grow.

### Starting procedural example: `student.py`

```python
name = input("Name: ")
house = input("House: ")
print(f"{name} from {house}")
```

This works, but it’s just a sequence of steps.

### Using functions for abstraction

```python
def main():
    name = get_name()
    house = get_house()
    print(f"{name} from {house}")


def get_name():
    return input("Name: ")


def get_house():
    return input("House: ")


if __name__ == "__main__":
    main()
```

### Returning multiple values with tuples

```python
def main():
    name, house = get_student()
    print(f"{name} from {house}")


def get_student():
    name = input("Name: ")
    house = input("House: ")
    return name, house


if __name__ == "__main__":
    main()
```

You can also “pack” the tuple:

```python
def main():
    student = get_student()
    print(f"{student[0]} from {student[1]}")
```

Tuples are **immutable**, so you can’t reassign elements (`student[1] = ...` fails).

### Using lists or dicts instead

Lists are mutable:

```python
return [name, house]
```

Dicts use key/value pairs:

```python
return {"name": name, "house": house}
```

This helps avoid confusion about “which index is name vs house”.

## Classes
- - -

A **class** is like a blueprint for creating your own data type.

### First class example

```python
class Student:
    ...


def get_student():
    student = Student()
    student.name = input("Name: ")
    student.house = input("House: ")
    return student
```

Here:
- `Student()` creates an **instance/object**
- `student.name` and `student.house` are **attributes** accessed via dot notation

### `__init__` constructor

```python
class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house
```

Now you can create a student like:

```python
return Student(name, house)
```

`self` refers to the object being created.

## `raise`
- - -

OOP encourages you to validate data inside the class.

You can raise exceptions if inputs are invalid:

```python
class Student:
    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
```

### `__str__` method

`__str__` defines how the object looks when printed:

```python
def __str__(self):
    return f"{self.name} from {self.house}"
```

So `print(student)` prints a friendly string.

### Adding your own methods (example: `charm`)
You can define methods that use an object’s attributes:

- Example uses a `match` statement to return a different emoji depending on a patronus.

## Decorators and Properties
- - -

Decorators start with `@`. They can define **properties** with getters and setters.

Example: validate `house` every time it’s set.

- `@property` defines a getter
- `@house.setter` defines a setter

The attribute stored internally is often `_house` (leading underscore suggests “don’t touch this directly”).

You can do the same for `name` with `@name.setter`.

## Connecting to Previous Work
- - -

You’ve used OOP all along without realizing it:

- `int` is a class (creating an int makes an object)
- `str` is a class (methods like `.lower()` are instance methods)
- `list` and `dict` are classes too

You can check types:

```python
print(type(50))          # int
print(type("hello"))     # str
print(type([]))          # list
print(type({}))          # dict
```

## Class Methods
- - -

Sometimes you want functionality on the class itself, not on an instance.

`@classmethod` uses `cls` instead of `self`.

Example: Sorting Hat

- Put `houses` as a class variable
- Call `Hat.sort(...)` without making an instance

Student example:

```python
@classmethod
def get(cls):
    name = input("Name: ")
    house = input("House: ")
    return cls(name, house)
```

Now you can do:

```python
student = Student.get()
```

## Static Methods
- - -

`@staticmethod` exists too (not deeply covered here). Static methods don’t receive `self` or `cls`.

## Inheritance
- - -

Inheritance lets you make a class that “inherits” from another.

Example:

- `Wizard` as a base class with a validated `name`
- `Student(Wizard)` and `Professor(Wizard)` inherit the name logic

`super().__init__(name)` calls the parent’s constructor.

## Inheritance and Exceptions
- - -

Exceptions form a class hierarchy.

Example structure:

- `BaseException`
  - `Exception`
    - `ValueError`
    - `ZeroDivisionError`
    - `KeyError`
    - etc.

This is why catching a broader exception can also catch its subclasses.

## Operator Overloading
- - -

Python lets you “overload” operators like `+` by defining special methods.

Example: `Vault`

- `__str__` defines printing
- `__add__` defines what `vault1 + vault2` means

Inside `__add__`:
- `self` is left side
- `other` is right side

It returns a new `Vault` that combines the values.

## Summing Up
- - -

In this lecture, you learned about:

- Object-oriented programming
- Classes
- Raising exceptions in classes
- Decorators and properties
- Class methods and static methods
- Inheritance
- Operator overloading
