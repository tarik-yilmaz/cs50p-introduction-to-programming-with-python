# Lecture 2: Loops
- - -

## Overview

- While Loops
- For Loops
- Improving with User Input
- More About Lists
- Length
- Dictionaries
- Mario
- Summing Up

## Loops

Loops are a way to do something over and over again.

Begin by typing:

```text
code cat.py
```

In the text editor, begin with the following code:

```python
print("meow")
print("meow")
print("meow")
```

Run the program:

```text
python cat.py
```

You’ll notice that the program meows three times.

In developing as a programmer, consider how you could improve areas of your code where you type the same thing over and over again. Imagine where one might want to “meow” 500 times. Loops enable you to create a block of code that executes repeatedly.

## While Loops
- - -

A `while` loop repeats a block of code over and over again while its condition is true.

Edit your code as follows:

```python
i = 3
while i != 0:
    print("meow")
```

Notice how this will execute `print("meow")` multiple times but will never stop. `while` loops work by repeatedly asking if the condition has been fulfilled. In this case, the interpreter is asking: “does `i` not equal zero?”

When you get stuck in a loop that executes forever, you can press `Ctrl+C` to break out of the loop.

To fix the loop, edit your code as follows:

```python
i = 3
while i != 0:
    print("meow")
    i = i - 1
```

Now the code executes properly, reducing `i` by 1 for each iteration through the loop.

### Iteration and Counting

The term **iteration** means one cycle through the loop.

- The first iteration is the **0th** iteration
- The second is the **1st** iteration
- In programming, we often count starting with `0`, then `1`, then `2`, …

We can further improve the code as follows:

```python
i = 1
while i <= 3:
    print("meow")
    i = i + 1
```

Notice that `i = i + 1` assigns the value of `i` from the right to the left. Above, we start `i` at one, like most humans count (1, 2, 3). It’s best practice in programming to begin counting with zero.

We can improve our code to start counting with zero:

```python
i = 0
while i < 3:
    print("meow")
    i += 1
```

Notice how changing the operator to `i < 3` allows our code to function as intended. Also, notice how `i += 1` is the same as `i = i + 1`.

This loop counts `i` up to, but not through, `3`.

## For Loops
- - -

A `for` loop is a different type of loop.

To understand a `for` loop, it helps to introduce a new variable type: a **list**.

A `for` loop iterates through a list of items. Modify your `cat.py` code as follows:

```python
for i in [0, 1, 2]:
    print("meow")
```

In this code:

- `i` begins with `0`, meows
- `i` is assigned `1`, meows
- `i` is assigned `2`, meows
- then the loop ends

### Using `range`

If you wanted to iterate up to a million, writing out the full list would not scale. Use `range` instead:

```python
for i in range(3):
    print("meow")
```

`range(3)` provides three values automatically: `0`, `1`, and `2`.

### Using `_` for unused loop variables

If you never use the loop variable `i`, you can replace it with `_`:

```python
for _ in range(3):
    print("meow")
```

Changing `i` to `_` has no impact on the program’s behavior.

### Repetition with strings

Consider:

```python
print("meow" * 3)
```

This prints:

```text
meowmeowmeow
```

To create a line break at the end of each meow:

```python
print("meow\n" * 3, end="")
```

By adding `end=""` and `\n`, you tell the interpreter to add a line break after each `meow`.

## Improving with User Input
- - -

Loops can be used to validate user input. A common pattern in Python is to use a `while` loop to validate input.

For example, prompting the user for a number greater than or equal to `0`:

```python
while True:
    n = int(input("What's n? "))
    if n < 0:
        continue
    else:
        break
```

This introduces two keywords:

- `continue`: go to the next iteration of the loop
- `break`: break out of the loop early

Here, if `n` is less than `0`, the program continues and reprompts. If `n` is greater than or equal to `0`, the loop breaks and the rest of the program runs.

### Removing redundant `continue`

In this case, `continue` is redundant. You can improve the code as follows:

```python
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")
```

This `while` loop will always run until `n` is greater than `0`.

### Improving with functions

We can further improve by using functions:

```python
def main():
    meow(get_number())


def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n


def meow(n):
    for _ in range(n):
        print("meow")


main()
```

Notice how a `return` statement returns the value of `n` back to `main()`.

## More About Lists
- - -

Consider the world of Hogwarts.

In the terminal, type:

```text
code hogwarts.py
```

In the text editor, code as follows:

```python
students = ["Hermione", "Harry", "Ron"]

print(students[0])
print(students[1])
print(students[2])
```

This prints each student by indexing into the list.

### Iterating over a list

You can iterate over the list with a loop:

```python
students = ["Hermione", "Harry", "Ron"]

for student in students:
    print(student)
```

We don’t use `_` here because `student` is explicitly used in the code.

## Length
- - -

You can use `len` to check the length of a list.

If you want to print each student and their position in the list:

```python
students = ["Hermione", "Harry", "Ron"]

for i in range(len(students)):
    print(i + 1, students[i])
```

`len` allows you to dynamically handle lists of any size.

## Dictionaries
- - -

`dict`s (dictionaries) associate **keys** with **values**.

### Using lists to associate values

You *could* use two lists:

```python
students = ["Hermione", "Harry", "Ron", "Draco"]
houses = ["Gryffindor", "Gryffindor", "Griffindor", "Slytherin"]
```

This requires keeping both lists in the same order, which becomes cumbersome as the lists grow.

### Using a dictionary

A better approach is a dictionary:

```python
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

print(students["Hermione"])
print(students["Harry"])
print(students["Ron"])
print(students["Draco"])
```

Dictionaries use `{}` curly braces. Instead of numeric indexes, you use keys (words).

Expected output:

```text
Gryffindor
Gryffindor
Gryffindor
Slytherin
```

### Iterating over a dictionary

Iterating over a dictionary yields keys:

```python
for student in students:
    print(student)
```

To print both keys and values:

```python
for student in students:
    print(student, students[student])
```

To make the output cleaner, add a separator:

```python
for student in students:
    print(student, students[student], sep=", ")
```

Example output:

```text
Hermione, Gryffindor
Harry, Gryffindor
Ron, Gryffindor
Draco, Slytherin
```

### List of dictionaries

If you want more data per student, you can use a list of dictionaries:

```python
students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]
```

Now iterate through each dictionary in the list:

```python
for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
```

`None` is used when there is no value.

## Mario
- - -

Remember the classic game Mario, where the hero jumps over bricks. Let’s create a textual representation.

Start with:

```python
print("#")
print("#")
print("#")
```

This repeats the same code. A loop is cleaner:

```python
for _ in range(3):
    print("#")
```

### Abstracting with functions

```python
def main():
    print_column(3)


def print_column(height):
    for _ in range(height):
        print("#")


main()
```

### Printing a row

```python
def main():
    print_row(4)


def print_row(width):
    print("?" * width)


main()
```

### Printing a square (nested loops)

Mario has both rows and columns of blocks. You can implement both with nested loops:

```python
def main():
    print_square(3)


def print_square(size):

    # For each row in square
    for i in range(size):

        # For each brick in row
        for j in range(size):

            # Print brick
            print("#", end="")

        # Print blank line
        print()


main()
```

### Further abstraction

```python
def main():
    print_square(3)


def print_square(size):
    for i in range(size):
        print_row(size)


def print_row(width):
    print("#" * width)


main()
```

## Summing Up
- - -

In this lecture, we addressed:

- Loops
- `while`
- `for`
- `len`
- `list`
- `dict`
