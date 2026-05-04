from um import count
import pytest

def test_find_one():
    assert count("um") == 1
    assert count("um?") == 1
    assert count(".um.") == 1

def test_find_in_text():
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2
    assert count("....Um, thanks, um...") == 2
    assert count("...um, thanks, Um...") == 2

def test_ignore_case():
    assert count("UM, thanks for the album.") == 1
    assert count("...UM, um, uM..., um") == 4
