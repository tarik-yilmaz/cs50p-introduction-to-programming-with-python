'''
Testing my twttr
In a file called `twtt.py`, reimplement `Setting up my twttr` from Problem Set 2, restructuring your code per the below,
wherein `shorten` expects a `str` as input and returns that same `str` but with all vowels (A, E, I, O, and U) omitted,
whether inputted in uppercase or lowercase.

Then, in a file called `test_twttr.py`, implement one or more functions that collectively test your implementation of
shorten thoroughly, each of whose names should begin with test_ so that you can execute your tests with:
`pytest test_twttr.py`
'''


from twttr import shorten

def main():
    test_shorten()


def test_shorten_vowels():
    assert shorten("Hello") == "Hll"
    assert shorten("World") == "Wrld"


def test_shorten_numbers():
    assert shorten("123") == "123"


def test_shorten_case():
    assert shorten("HELLO") == "HLL"


def test_shorten_punctuation():
    assert shorten("Hello?") == "Hll?"


def test_shorten_all_vowels():
    assert shorten("AEIOU") == ""
    assert shorten("aeiou") == ""

