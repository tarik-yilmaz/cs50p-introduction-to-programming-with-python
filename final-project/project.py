import cmath
from pyfiglet import Figlet
f = Figlet(font='starwars')


def main():
    introduction()
    usage()
    run()

def run():
    while True:
        user_input = input("What shall we calculate: ")
        match user_input.lower():
            case 'h':
                usage()
            case 'q':
                print("Goodbye!")
                break

            case '1':
                try:
                    a, b = input("Enter two numbers, separated with a comma: ").lstrip().split(",")
                    a = int(a)
                    b = int(b)
                    print(f"The greatest common divisor of {a} and {b} is {calculate_gcd(a, b)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '2':
                try:
                    a, b = input("Enter two numbers, separated with a comma: ").lstrip().split(",")
                    a = int(a)
                    b = int(b)
                    print(f"The least common multiple of {a} and {b} is {calculate_lcm(a, b)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '3':
                try:
                    number = int(input("Enter a number: ").lstrip())
                    print(f"The number {number} is {is_prime(number)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '4':
                try:
                    number = int(input("Enter a number: ").lstrip())
                    print(f"The prime factors of {number} is {get_prime_factors(number)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '5':
                try:
                    number = int(input("Enter a number: ").lstrip())
                    print(f"The fibonacci sequenze for {number} is: {generate_fibonacci(number)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '6':
                try:
                    a, b = input("Enter a fraction separated with \"/\": ").lstrip().split("/")
                    a = int(a)
                    b = int(b)
                    print(f"Simplyfing the fraction {a} / {b} = {simplify_fraction(a, b)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '7':
                try:
                    a, b, c = (input("Enter three integers separated with a comma: ").lstrip().split(","))
                    a = int(a)
                    b = int(b)
                    c = int(c)
                    print(f"The solutions to the quadratic function of {a}, {b}, and {c} is: {solve_quadratic(a, b, c)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '8':
                try:
                    number = int(input("Enter an integer: ").lstrip())
                    print(f"The conversion of {number} to binary is: {decimal_to_binary(number)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

            case '9':
                try:
                    number = input("Enter a binary number: ").lstrip()
                    print(f"The conversion of the binary number {number} is: {binary_to_decimal(number)}")
                except ValueError as error:
                    print(f"Invalid input: {error}")

def usage():
    print("\n---Enter one of the following---")
    print("h:  Print the usage")
    print("q:  To end the program")
    print("1:  Calculate the greatest common divisor (Gcd)")
    print("2:  Calculate the least common multiple (lcm)")
    print("3:  Check if a number is prime")
    print("4:  Get all the prime factors of a numer")
    print("5:  Generate a fibonacci sequence")
    print("6:  Simplify a fraction")
    print("7:  Solve a quadratic function")
    print("8:  Convert a decimal number to binary")
    print("9:  Convert a binary number to decimal")


def introduction():
    print("**********************************************************")
    print("**********************************************************")
    print(f.renderText('House'), end="")
    print(f.renderText('Of'), end="")
    print(f.renderText('Math'), end="")
    print("**********************************************************")
    print("**********************************************************")

def calculate_gcd(a, b):
    # Convert numbers to positive values to handle negative inputs correctly.
    a = abs(a)
    b = abs(b)

    # If one number is zero, the gcd is the other number.
    if a == 0 or b == 0:
        return max(a, b)

    # Start with the smaller number as the largest possible gcd.
    result = min(a, b)

    # Count down until a number divides both a and b.
    while result > 0:
        if a % result == 0 and b % result == 0:
            break
        result -= 1

    return result


def calculate_lcm(a, b):
    # If one number is zero, the lcm is zero.
    if a == 0 or b == 0:
        return 0

    # Use the relationship between gcd and lcm.
    return abs((a // calculate_gcd(a, b)) * b)


def is_prime(n):

    if n < 0:
        raise ValueError("Input must not be negative")

    # Numbers less than or equal to 1 are not prime.
    if n <= 1:
        return "not prime."

    # Check if n has any divisor other than 1 and itself.
    for i in range(2, n):
        if n % i == 0:
            return "not prime."

    return "prime."


def get_prime_factors(n):

    if n < 0:
        raise ValueError("Input must not be negative")

    # Store all prime factors in a list.
    factor_list = []

    # Try every number from 2 up to n.
    for i in range(2, n + 1):

        # Divide n by i as long as i is a factor.
        while n % i == 0 and n > 0:
            factor_list.append(i)
            n = n // i

    return factor_list


def generate_fibonacci(n):
    # Negative positions are not allowed.
    if n < 0:
        raise ValueError("Input must not be negative")

    # Store the Fibonacci sequence in a list.
    sequence = []

    # Fibonacci starts with 0 and 1.
    a = 0
    b = 1

    # Generate n Fibonacci numbers.
    for i in range(n):
        sequence.append(a)
        c = a + b
        a = b
        b = c

    return sequence


def simplify_fraction(numerator, denominator):
    # A fraction cannot have zero as denominator.
    if denominator == 0:
        raise ValueError("Denominator cannot be zero")

    # Use the gcd to reduce the fraction.
    gcd = calculate_gcd(abs(numerator), abs(denominator))

    simplified_numerator = numerator // gcd
    simplified_denominator = denominator // gcd

    # Keep the negative sign in the numerator, not in the denominator.
    if simplified_denominator < 0:
        simplified_numerator *= -1
        simplified_denominator *= -1

    return f"{simplified_numerator}/{simplified_denominator}"


def solve_quadratic(a, b, c):
    # If a is zero, the equation is not quadratic.
    if a == 0:
        raise ValueError("a cannot be zero")

    # Calculate the discriminant.
    dis = (b**2) - (4 * a * c)

    # Calculate both solutions using the quadratic formula.
    ans1 = (-b - cmath.sqrt(dis)) / (2 * a)
    ans2 = (-b + cmath.sqrt(dis)) / (2 * a)

    return ans1, ans2


def decimal_to_binary(n):
    # Negative numbers are not supported in this simple version.
    if n < 0:
        raise ValueError("Input must not be negative")

    # Special case: binary representation of 0 is "0".
    if n == 0:
        return "0"

    res = ''

    # Repeatedly divide by 2 and store the remainders.
    while n > 0:
        res = str(n % 2) + res
        n //= 2

    return res


def binary_to_decimal(n):
    # Convert input to string so we can check each digit.
    n = str(n)

    decimal = 0

    # Read every binary digit from left to right.
    for digit in n:

        # Binary numbers may only contain 0 and 1.
        if digit not in "01":
            raise ValueError("Input must be a binary number")

        # Shift current value left by multiplying by 2, then add the digit.
        decimal = decimal * 2 + int(digit)

    return decimal


if __name__ == "__main__":
    main()