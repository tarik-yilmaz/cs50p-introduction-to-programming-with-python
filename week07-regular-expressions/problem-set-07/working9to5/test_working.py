import pytest
from working import convert

def test_convert_only_hours():
    assert convert("9 am to 5 pm") == "09:00 to 17:00"
    assert convert("12 am to 12 pm") == "00:00 to 12:00"

def test_convert_hours_and_minutes():
    assert convert("9:00 am to 5:00 pm") == "09:00 to 17:00"
    assert convert("12:00 am to 12:00 pm") == "00:00 to 12:00"


def test_convert_case():
    assert convert("10 AM to 5 pm") == "10:00 to 17:00"
    assert convert("10 am to 5 PM") == "10:00 to 17:00"
    assert convert("10 AM to 5 PM") == "10:00 to 17:00"


def test_convert_out_of_range():
    with pytest.raises(ValueError):
        convert("9:60 am to 5:60 pm")

    with pytest.raises(ValueError):
        convert("9:60 am to 5:00 pm")

    with pytest.raises(ValueError):
        convert("10:00 am to 5:60 pm")

    with pytest.raises(ValueError):
        convert("9:60 pm to 5:00 am")

    with pytest.raises(ValueError):
        convert("10:00 pm to 5:60 am")

    with pytest.raises(ValueError):
        convert("09:00 am - 17:00 pm")

    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")


