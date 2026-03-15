# Lecture 4: Libraries
- - -

- Libraries
- Random
- Statistics
- Command-Line Arguments
- slice
- Packages
- APIs
- Making Your Own Libraries
- Summing Up

## Libraries
- - -

Generally, libraries are bits of code written by you or others that you can use in your program.

- Python allows you to share functions or features with others as **modules**.
- If you copy/paste code from an old project, chances are you could turn that code into a module/library you can reuse.

## Random
- - -

`random` is a library that comes with Python.

You can import a module with `import`.

### `random.choice(seq)`

Create `generate.py`:

```text
code generate.py
```

Then write:

```python
import random

coin = random.choice(["heads", "tails"])
print(coin)
```

This randomly selects one value from the list with roughly a 50/50 chance.

### Importing a specific function

Instead of importing the whole module, you can import just what you need:

```python
from random import choice

coin = choice(["heads", "tails"])
print(coin)
```

Now you can call `choice(...)` without writing `random.choice(...)`.

### `random.randint(a, b)`

Generates a random integer between `a` and `b`:

```python
import random

number = random.randint(1, 10)
print(number)
```

### `random.shuffle(x)`

Shuffles a list in place (returns no value):

```python
import random

cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)
```

You can learn more in Python’s documentation of `random`.

## Statistics
- - -

Python includes a `statistics` library.

Example: mean/average:

Create `average.py`:

```text
code average.py
```

Then write:

```python
import statistics

print(statistics.mean([100, 90]))
```

The `mean` function takes a list of values and prints the average.

You can learn more in Python’s documentation of `statistics`.

## Command-Line Arguments
- - -

So far, we’ve provided values inside the program. Command-line arguments let the user provide input when running the program.

### `sys.argv`

`sys` is a module that provides access to command-line arguments.

- `sys.argv` is a list of what the user typed.
- `sys.argv[0]` is the program name (e.g., `name.py`).
- `sys.argv[1]` is the first argument after the filename.

Example: create `name.py`:

```python
import sys

print("hello, my name is", sys.argv[1])
```

Run:

```text
python name.py David
```

Output:

```text
hello, my name is David
```

### Handling missing arguments

If the user runs:

```text
python name.py
```

then `sys.argv[1]` doesn’t exist, causing “list index out of range”.

You can catch this:

```python
import sys

try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments")
```

### Better validation with `len(sys.argv)`

```python
import sys

if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("hello, my name is", sys.argv[1])
```

### Exiting early with `sys.exit`

You can keep error checks separate by exiting early:

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many arguments")

print("hello, my name is", sys.argv[1])
```

- `sys.exit(...)` stops the program immediately if there’s an error.

You can learn more in Python’s documentation of `sys`.

## slice
- - -

A **slice** lets you take part of a list, choosing a start and end.

Example: printing all arguments:

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv:
    print("hello, my name is", arg)
```

This prints `name.py` too, because `sys.argv[0]` is the filename.

To skip it, slice from index 1 to the end:

```python
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print("hello, my name is", arg)
```

## Packages
- - -

Python is popular because of third-party libraries called **packages**.

- PyPI is a directory of third-party packages.
- `pip` is Python’s package manager.

Example package: `cowsay`

Install:

```text
pip install cowsay
```

Example `say.py`:

```python
import cowsay
import sys

if len(sys.argv) == 2:
    cowsay.cow("hello, " + sys.argv[1])
```

Run:

```text
python say.py David
```

You can also use other characters:

```python
if len(sys.argv) == 2:
    cowsay.trex("hello, " + sys.argv[1])
```

## APIs
- - -

APIs (“application program interfaces”) let your program connect to other services.

### `requests` package

Install:

```text
pip install requests
```

Example: Apple iTunes Search API returns JSON.

Create `itunes.py`:

```python
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
print(response.json())
```

Python converts JSON to a dictionary automatically, but it can be hard to read.

### Pretty-print JSON with `json.dumps`

```python
import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
print(json.dumps(response.json(), indent=2))
```

### Accessing specific fields

Increase the limit and print track names:

```python
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])

o = response.json()
for result in o["results"]:
    print(result["trackName"])
```

You can learn more about `requests` and JSON in Python’s documentation.

## Making Your Own Libraries
- - -

You can create your own library by writing reusable functions in a module.

Create `sayings.py`:

```python
def hello(name):
    print(f"hello, {name}")


def goodbye(name):
    print(f"goodbye, {name}")
```

This file does nothing by itself, but can be imported by other programs.

Example usage in a new `say.py`:

```python
import sys
from sayings import goodbye

if len(sys.argv) == 2:
    goodbye(sys.argv[1])
```

## Summing Up
- - -

Libraries extend the abilities of Python.

- Some libraries come with Python and can be imported directly.
- Third-party libraries are installed with `pip`.
- You can create your own modules to reuse and share code.

In this lecture, you learned about:

- Libraries
- Random
- Statistics
- Command-Line Arguments
- slice
- Packages
- APIs
- Making Your Own Libraries
