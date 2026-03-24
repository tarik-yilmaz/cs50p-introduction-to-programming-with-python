'''
In a file called `fuel.py`, reimplement `Fuel Gauge` from Problem Set 3, restructuring your code per the below, wherein:

- `convert` expects a `str` in `X/Y` format as input, wherein `X` is a non-negative integer and `Y` is a positive integer,
and returns that fraction as a percentage rounded to the nearest `int` between `0` and `100`, inclusive.
If `X` and/or `Y` is not an integer, or if `X` is greater than `Y`, then `convert` should raise a `ValueError`.
If `Y` is `0`, then `convert` should raise a `ZeroDivisionError`.

- `gauge` expects an `int` and returns a `str` that is:
    `"E"` if that `int` is less than or equal to `1`,
    `"F"` if that `int` is greater than or equal to `99`,
    and `"Z%"` otherwise, wherein `Z` is that same `int`.

Then, in a file called `test_fuel.py`, implement two or more functions that collectively test your implementations of `convert`
and `gauge` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:
pytest test_fuel.py
'''

from fuel import convert, gauge
import pytest

def test_fuel_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_fuel_convert_x_greater_y():
    with pytest.raises(ValueError):
        convert("2/1")

def test_fuel_convert_fraction_less_zero():
    with pytest.raises(ValueError):
        convert("-1/-1")

def test_fuel_convert_string_input():
    with pytest.raises(ValueError):
        convert("cat/dog")

def test_fuel_convert_wrong_operator():
    with pytest.raises(ValueError):
        convert("3*3")

def test_fuel_convert():
    assert convert("0/1") == 0
    assert convert("1/100") == 1
    assert convert("3/4") == 75
    assert convert("2/3") == 67

def test_fuel_gauge_empty():
    assert gauge(0) == "E"
    assert gauge(1) == "E"

def test_fuel_gauge_full():
    assert gauge(99) == "F"
    assert gauge(100) == "F"

def test_fuel_gauge_output():
    assert gauge(25) == "25%"
    assert gauge(50) == "50%"
    assert gauge(75) == "75%"
