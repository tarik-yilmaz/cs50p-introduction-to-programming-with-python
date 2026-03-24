'''
In a file called `bank.py`, reimplement `Home Federal Savings Bank` from `Problem Set 1, restructuring your code per the below,
wherein `value` expects a `str` as input and returns an `int`, namely `0` if that `str` starts with “hello”, `20` if
that `str` starts with an “h” (but not “hello”), or `100` otherwise, treating the `str` case-insensitively.
You can assume that the string passed to the `value` function will not contain any leading spaces. Only `main` should call `print`.

Then, in a file called `test_bank.py`, implement three or more functions that collectively test your implementation of `value`
thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:
pytest test_bank.py
'''

from bank import value

def test_value_zero():
    assert value("hello") == 0
    assert value("HELLO") == 0
    assert value("hello world") == 0
    assert value("hello, world") == 0
    assert value("HELLO, WORLD") == 0
    assert value("hellohello") == 0
    assert value("hellooooo") == 0

def test_value_twenty():
    assert value("h") == 20
    assert value("H") == 20
    assert value("howdy") == 20
    assert value("hhh") == 20
    assert value("how you all doing?") == 20
    assert value("HOW YOU ALL DOING?") == 20

def test_value_hundred():
    assert value("What's up?") == 100
    assert value("WHATS' UP?") == 100
    assert value("Yo yo yo") == 100
    assert value("This is CS50!") == 100
    assert value("THIS IS CS50!") == 100
    assert value("") == 100


def test_value_numbers():
    assert value("1") == 100
    assert value("123.00") == 100
    assert value("-123") == 100
