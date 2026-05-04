import pytest
from project import (
    calculate_gcd,
    calculate_lcm,
    is_prime,
    get_prime_factors,
    generate_fibonacci,
    simplify_fraction,
    solve_quadratic,
    binary_to_decimal,
    decimal_to_binary,
)


def test_calculate_gcd():
    assert calculate_gcd(6, 3) == 3
    assert calculate_gcd(5, 5) == 5
    assert calculate_gcd(-6, -3) == 3
    assert calculate_gcd(-6, 3) == 3
    assert calculate_gcd(6, -3) == 3
    assert calculate_gcd(0, 0) == 0

    with pytest.raises(TypeError):
        calculate_gcd("5", "10")


def test_calculate_lcm():
    assert calculate_lcm(10, 5) == 10
    assert calculate_lcm(-5, -10) == 10
    assert calculate_lcm(-5, 10) == 10
    assert calculate_lcm(5, -10) == 10
    assert calculate_lcm(0, 0) == 0

    with pytest.raises(TypeError):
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
    assert get_prime_factors(12) == [2, 2, 3]

    with pytest.raises(ValueError):
        get_prime_factors(-1)


def test_generate_fibonacci():
    assert generate_fibonacci(0) == []
    assert generate_fibonacci(1) == [0]
    assert generate_fibonacci(5) == [0, 1, 1, 2, 3]

    with pytest.raises(ValueError):
        generate_fibonacci(-1)


def test_simplify_fraction():
    assert simplify_fraction(10, 10) == "1/1"
    assert simplify_fraction(-10, -10) == "1/1"
    assert simplify_fraction(10, -10) == "-1/1"
    assert simplify_fraction(-10, 10) == "-1/1"
    assert simplify_fraction(2, 4) == "1/2"

    with pytest.raises(ValueError):
        simplify_fraction(10, 0)


def test_solve_quadratic():
    assert solve_quadratic(1, -3, 2) == (1 + 0j, 2 + 0j)
    assert solve_quadratic(1, 2, 1) == (-1 + 0j, -1 + 0j)

    with pytest.raises(ValueError):
        solve_quadratic(0, 2, 1)


def test_decimal_to_binary():
    assert decimal_to_binary(0) == "0"
    assert decimal_to_binary(1) == "1"
    assert decimal_to_binary(2) == "10"
    assert decimal_to_binary(5) == "101"
    assert decimal_to_binary(10) == "1010"

    with pytest.raises(ValueError):
        decimal_to_binary(-1)


def test_binary_to_decimal():
    assert binary_to_decimal("0") == 0
    assert binary_to_decimal("1") == 1
    assert binary_to_decimal("10") == 2
    assert binary_to_decimal("101") == 5
    assert binary_to_decimal("1010") == 10

    with pytest.raises(ValueError):
        binary_to_decimal("102")