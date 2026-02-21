## Functions and Programs in Python (Quick Study Notes)

### What is a program?
- A program is code that is executed **top to bottom**.
- Python provides tools like **variables, conditionals, loops**, and especially **functions**.

### What is a function?
- A function is a **block of code** that (optionally) takes **input** and produces **output**.
- Think of it like a **verb** you can run inside your program.

---

## Built-in function: `print()`
- `print()` outputs text to the terminal.
- A common clue that something is a function call: the **parentheses `()`** after its name.

```python
print("Hello, world!")
print("This is CS50P")
```

### Functions with no input
- Some function calls can be made without arguments
```text
python hello.py
```

### Defining your own functions: `def`

- You define a function with `def` (short for “define”).
- Syntax: `def name():` with a **colon** at the end.
- Code inside the function must be indented.

```python
def main():
    print("Hello, world!")
    print("This is CS50P")

```

### Important: Defining != Running
- Using `def` **defines** a function, but does **not** execute it automatically.
- You must **call** the function (run it), usually at the bottom of the file:

```python
def main():
    print("Hello, world!")
    print("This is CS50P")

main()
```

### Exectution order (top-to-bottom)

Python reads the file in this order:
1. It defines `main`
2. It stores what should run when `main()` is called
3. It reaches `main()` and executes the code inside