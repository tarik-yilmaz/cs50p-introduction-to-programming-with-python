import pytest
from project import calculate_gcd, calculate_lcm, is_prime, get_prime_factors, generate_fibonacci, simplify_fraction, solve_quadratic, binary_to_decimal, decimal_to_binary


def test_calculate_gcd():
    assert calculate_gcd(6, 3) == 3
    assert calculate_gcd(5, 5) == 5
    assert calculate_gcd(-6, -3) == 3
    assert calculate_gcd(-6, 3) == 3
    assert calculate_gcd(6, -3) == 3
    assert calculate_gcd(0, 0) == 0

    with pytest.raises(ValueError):
        calculate_gcd("5", "10")

def test_calculate_lcm():
    assert calculate_lcm(10, 5) == 10
    assert calculate_lcm(-5, -10) == 10
    assert calculate_lcm(-5, 10) == 10
    assert calculate_lcm(5, -10) == 10
    assert calculate_lcm(0, 0) == 0

    with pytest.raises(ValueError):
        calculate_lcm("5", "10")

def test_is_prime():
    assert is_prime(1) == "not prime."
    assert is_prime(2) == "prime."
    assert is_prime(7) == "prime."
    assert is_prime(0) == "not prime."

    with pytest.raises(ValueError):
        is_prime(-1)

def test_get_prime_factors():
    assert get_prime_factors(0) == []
    assert get_prime_factors(1) == []
    assert get_prime_factors(5) == [5]
    assert get_prime_factors(10) == [2, 5]

    with pytest.raises(ValueError):
        get_prime_factors(-1)

def test_generate_fibonacci():
    assert generate_fibonacci(0) == [0]
    assert generate_fibonacci(1) == [1]
    assert generate_fibonacci(5) == [0, 1, 1, 2, 3]

    with pytest.raises(ValueError):
        generate_fibonacci(-1)

def test_simplify_fraction():
    assert simplify_fraction(10, 10) == "1/1"
    assert simplify_fraction(-10, -10) == "1/1"
    assert simplify_fraction(-10, 10) == "1/1"

    with pytest.raises(ValueError):
        simplify_fraction(10, 0)

def test_solve_quadratic():
    ...

def test_decimal_to_binary():
    ...

def test_binary_to_decimal():
    ...