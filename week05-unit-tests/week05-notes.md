# Lecture 5: Unit Tests
- - -

## Overview

- Unit Tests
- `assert`
- `pytest`
- Testing Strings
- Organizing Tests into Folders
- Summing Up

## Unit Tests
- - -

Up until now, you have likely tested your code using `print` statements, or relied on CS50’s automated tests.

In real software development, it’s common to write **tests** for your own code.

### Example: `calculator.py`

Create `calculator.py`:

```python
def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))


def square(n):
    return n * n


if __name__ == "__main__":
    main()
```

You can test manually (e.g., input `2` and expect `4`), but manual testing can miss “corner cases.”

### First test file: `test_calculator.py`

Create `test_calculator.py`:

```python
from calculator import square


def main():
    test_square()


def test_square():
    if square(2) != 4:
        print("2 squared was not 4")
    if square(3) != 9:
        print("3 squared was not 9")


if __name__ == "__main__":
    main()
```

When you run `python test_calculator.py`, you might see no output, which could mean:

- everything is correct, or
- your tests didn’t cover a failing case.

## `assert`
- - -

Python has an `assert` statement to express that something must be true.

Refactor your test to:

```python
from calculator import square


def main():
    test_square()


def test_square():
    assert square(2) == 4
    assert square(3) == 9


if __name__ == "__main__":
    main()
```

If an assertion fails, Python raises an `AssertionError`.

### Demonstrating failure

If you “break” `square` by changing `*` to `+`:

```python
def square(n):
    return n + n
```

Then running the tests will raise an `AssertionError`.

### Adding more tests

You can assert more cases:

- positive numbers
- negative numbers
- zero

But adding custom messages with `try/except AssertionError` becomes verbose. This motivates using a testing framework.

## `pytest`
- - -

`pytest` is a third-party library that makes unit testing easier.

Install it:

```text
pip install pytest
```

If your `test_calculator.py` contains multiple `assert`s, you can run:

```text
pytest test_calculator.py
```

`pytest` will:

- run your test functions
- show which assertions failed
- give readable output about expected vs actual results

### Splitting tests into multiple functions

Instead of one big test function, split them:

```python
from calculator import square


def test_positive():
    assert square(2) == 4
    assert square(3) == 9


def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9


def test_zero():
    assert square(0) == 0
```

`pytest` will run **all** test functions, even if one fails, giving you more feedback at once.

### Testing exceptions with `pytest.raises`

You can test that your function raises an error for invalid input:

```python
import pytest
from calculator import square


def test_str():
    with pytest.raises(TypeError):
        square("cat")
```

## Testing Strings
- - -

Consider:

```python
def hello(to="world"):
    print("hello,", to)
```

This prints output but returns `None`, so tests like:

```python
assert hello("David") == "hello, David"
```

won’t work because `hello(...)` doesn’t return a string.

### Better: return a string

Refactor to:

```python
def hello(to="world"):
    return f"hello, {to}"
```

Now you can test:

```python
from hello import hello


def test_default():
    assert hello() == "hello, world"


def test_argument():
    assert hello("David") == "hello, David"
```

## Organizing Tests into Folders
- - -

It’s common to place tests in a folder.

1. Create a folder:

```text
mkdir test
```

2. Create a test file inside it:

```text
code test/test_hello.py
```

3. Put tests in that file:

```python
from hello import hello


def test_default():
    assert hello() == "hello, world"


def test_argument():
    assert hello("David") == "hello, David"
```

### Add `__init__.py`

To make the folder import-friendly for pytest, create:

```text
code test/__init__.py
```

It can be empty.

Now you can run all tests in the folder:

```text
pytest test
```

## Summing Up
- - -

Unit tests help you verify your code automatically.

In this lecture, you learned about:

- Unit tests
- `assert`
- `pytest`
- Testing return values vs print output
- Organizing tests into folders
