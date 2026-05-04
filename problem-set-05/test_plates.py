'''
In a file called `plates.py`, reimplement `Vanity Plates` from Problem Set 2, restructuring your code per the below, wherein
`is_valid` still expects a `str` as input and returns `True` if that `str` meets all requirements and `False` if it does
not, but `main` is only called if the value of `__name__` is `"__main__"`:

Then, in a file called `test_plates.py`, implement four or more functions that collectively test your implementation
of `is_valid` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:
pytest test_plates.py
'''

from plates import is_valid

def test_is_valid_start_two_letters():
    assert is_valid("AA") == True
    assert is_valid("ZZ") == True
    assert is_valid("11") == False
    assert is_valid("A1") == False
    assert is_valid("1A") == False


def test_is_valid_max_six_char():
    assert is_valid("AA1234") == True
    assert is_valid("AAAAAA") == True
    assert is_valid("AA12345") == False
    assert is_valid("") == False

def test_is_valid_numbers():
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False
    assert is_valid("AAA220") == True
    assert is_valid("AAA022") == False
    assert is_valid("BB10") == True
    assert is_valid("BB01") == False



def test_is_valid_case():
    assert is_valid("aa") == True
    assert is_valid("zz") == True
    assert is_valid("a1") == False
    assert is_valid("1a") == False
    assert is_valid("aa1234") == True
    assert is_valid("aaaaaa") == True


def test_is_valid_punctuation():
    assert is_valid("AA?") == False
    assert is_valid("AA!") == False
    assert is_valid("AA A") == False
    assert is_valid("A1?") == False
    assert is_valid("AA?AAA") == False
    assert is_valid("AA__A") == False
