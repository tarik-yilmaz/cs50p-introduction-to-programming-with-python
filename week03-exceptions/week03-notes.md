# Lecture 3: Exceptions
- - -

## Overview

- Exceptions
- Runtime Errors
- `try`
- `else`
- Creating a Function to Get an Integer
- `pass`
- Summing Up

## Exceptions

**Exceptions** are things that go wrong within our code while the program is running.

Example: create a file with an intentional mistake:

```text
code hello.py
```

Then write (with the intentional error):

```python
print("hello, world)
```

Running:

```text
python hello.py
```

produces an error. The interpreter reports a **SyntaxError**. Syntax errors generally mean you should double-check that you typed your code correctly.

You can learn more in Python’s documentation of Errors and Exceptions.

## Runtime Errors
- - -

Runtime errors refer to errors created by unexpected behavior while your code runs.

Example: create a program that expects a number:

```text
code number.py
```

Then write:

```python
x = int(input("What's x? "))
print(f"x is {x}")
```

Because users can input unexpected text (like `"cat"`) or even nothing, your program may raise an error.

If you run the program and type `cat`, you’ll see:

- `ValueError: invalid literal for int() with base 10: 'cat'`

This means `int(...)` cannot convert the text `"cat"` into a number.

As programmers, we should be defensive and handle incorrect input.

You can learn more in Python’s documentation of Errors and Exceptions.

## `try`
- - -

In Python, `try` and `except` let you handle errors gracefully.

Modify your code as follows:

```python
try:
    x = int(input("What's x?"))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")
```

- Inputting `50` will work.
- Inputting `cat` triggers the error handling message.

### Try as few lines as possible

Best practice: only wrap the lines that might fail.

If you try to narrow it down like this:

```python
try:
    x = int(input("What's x?"))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")
```

You now risk a **NameError** because `x` might never be assigned if the conversion fails.

## `else`
- - -

Use `else` to run code only if no exception occurred:

```python
try:
    x = int(input("What's x?"))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")
```

### Reprompting the user with a loop

Instead of ending the program when input is invalid, keep asking:

```python
while True:
    try:
        x = int(input("What's x?"))
    except ValueError:
        print("x is not an integer")
    else:
        break

print(f"x is {x}")
```

- `while True` loops forever
- `break` exits the loop once input is valid

## Creating a Function to Get an Integer
- - -

Because getting an integer is common, you can create a helper function.

Version 1 (break + return after loop):

```python
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            x = int(input("What's x?"))
        except ValueError:
            print("x is not an integer")
        else:
            break
    return x


main()
```

Version 2 (return directly inside `else`):

```python
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            x = int(input("What's x?"))
        except ValueError:
            print("x is not an integer")
        else:
            return x


main()
```

Version 3 (shorter: return directly in `try`):

```python
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            return int(input("What's x?"))
        except ValueError:
            print("x is not an integer")


main()
```

## `pass`
- - -

If you prefer not to warn the user and simply reprompt, you can use `pass`:

```python
def main():
    x = get_int()
    print(f"x is {x}")


def get_int():
    while True:
        try:
            return int(input("What's x?"))
        except ValueError:
            pass


main()
```

In some cases, you’ll want to explain the error clearly. In other cases, you might just want to ask again.

### Refinement: pass in the prompt

To avoid hardcoding the prompt inside `get_int`, pass it in:

```python
def main():
    x = get_int("What's x? ")
    print(f"x is {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()
```

You can learn more in Python’s documentation of `pass`.

## Summing Up
- - -

Errors are inevitable in your code. You can use what you learned to help prevent these errors.

In this lecture, you learned about:

- Exceptions
- Value Errors
- Runtime Errors
- `try`
- `else`
- `pass`
