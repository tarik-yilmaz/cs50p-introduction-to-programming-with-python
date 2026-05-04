from jar import Jar
import pytest

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    with pytest.raises(ValueError):
        Jar(0)


def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5

def test_deposit_over_limit():
    jar = Jar(15)
    with pytest.raises(ValueError):
        jar.deposit(16)


def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3


def test_withdraw_under_limit():
    jar = Jar(10)
    with pytest.raises(ValueError):
        jar.withdraw(11)
