# House of Math

### Video URL: https://youtu.be/z4qAIKWrdKA

### Who am I?
Name: Tarik Yilmaz
Github: `tarik-yilmaz`
Location: Austria/Vienna
Date of recording: 05/04/2026

### Description:
**House of Math** is a command-line math calculator for various mathematical functions. It is build modular with functions and is therefore easily extensible.
The idea came from the purpose of my study at the Technical University of Applied Sciences in Vienna, where I'm currently pursuing a degree in Computer Science.
It is often the case that I need some mathematical functions and have always have to search in browser for the function and so I have to open more than two or three browser.
So I asked myself the question, what if I had a program with all the functions I need at a regular basis? And so was the idea of House of Math bourne.

It uses only the `pyfiglet` and `cmath` library. With `pyfiglet`, we gain access to various fonts and it is only used to print the program headline in a fashionable way using
the `starwars` font. `cmath` on the other hand is only used one time solve a quadratic formula more easier.
- - -

### Covered Functions in the Project
The following functions are build from top to bottom in the project:

**main()**: The entry point of the program. Only consisting of three functions to run the whole program, so the main function looks very clean.
- - -

**run()**: This function handles all the user input in an endless while loop and uses a `match` switch with all the cases. It also handles exception handling for user input and
is responsible for ending the program with the input of the character `q` as the input is case insensitive, `Q` would also work. With the input of `h` or `H`, you can call the usage manual.
- - -

**usage()**: This function prints the manual of the program. It explains briefly which functions are available and how to call them.
- - -

**introduction()**: This function prints the header of the program with the formatted style of `starwars` using the library `pyfiglet` as shown in the CS50P course.
- - -

**calculate_gcd(a, b)**: This function takes two parameters and calculates the greatest common divisor of two given numbers. It also handles negative numbers by converting the parameters with the `abs` function.
Then it checks if one of the parameters is zero and if so, it returns the greater one using the built-in `max` function.
- - -

**calculate_lcm(a, b)**: This function calculates the least common multiple of two numbers. It uses the mathematical relationship between GCD and LCM and reuses the `calculate_gcd` function, which improves modularity and avoids duplicate logic.
- - -

**is_prime(n)**: This function checks whether a number is prime or not. It raises a `ValueError` if a negative number is given, because prime numbers are only defined for non-negative integers. The function iterates from 2 up to n-1 to check for divisors.
- - -

**get_prime_factors(n)**: This function returns a list of all prime factors of a given number. It repeatedly divides the number by possible factors and stores them in a list. It also raises a `ValueError` for negative inputs.
- - -

**generate_fibonacci(n)**: This function generates a Fibonacci sequence with `n` elements and returns it as a list. It uses an iterative approach with two variables to build the sequence step by step. Negative inputs are not allowed and will raise a `ValueError`.
- - -

**simplify_fraction(numerator, denominator)**: This function simplifies a fraction by dividing numerator and denominator by their greatest common divisor. It ensures that the denominator is never zero and keeps the negative sign in the numerator.
- - -

**solve_quadratic(a, b, c)**: This function solves a quadratic equation using the quadratic formula. It uses the `cmath` library to also support complex solutions. If `a` is zero, the function raises a `ValueError` because the equation would no longer be quadratic.
- - -

**decimal_to_binary(n)**: This function converts a decimal number into its binary representation as a string. It repeatedly divides the number by 2 and builds the binary number step by step. Negative numbers are not supported.
- - -

**binary_to_decimal(n)**: This function converts a binary number (given as a string) into a decimal number. It validates that the input only consists of `0` and `1` and raises a `ValueError` otherwise.
- - -

### Error Handling

A key design decision in this project was to separate error handling from the core logic of the functions. Each mathematical function validates its own input and raises a `ValueError` if the input is invalid.
The `run()` function then catches these errors using `try/except` blocks and prints a user-friendly message without stopping the program. This allows the application to continue running even after invalid input.

- - -

### Project Structure

The project consists of the following files:

- `project.py`: Contains the main program logic, all mathematical functions, and user interaction.
- `test_project.py`: Contains unit tests for the most important functions using `pytest`.
- `requirements.txt`: Lists external dependencies required to run the project (`pyfiglet`).

- - -

### Design Decisions

One important design decision was to keep the program modular. Each functionality is implemented as a separate function, which makes the code easier to read, test, and extend.
Another decision was to use a `match-case` structure for user input instead of multiple `if-elif` statements, as it improves readability and structure.

The program is designed as a command-line tool to keep it simple and focused on logic rather than graphical user interfaces.

- - -

### Future Improvements

There are several possible improvements for this project:

- Adding more mathematical functions (e.g. matrix operations or statistics)
- Improving performance of some algorithms (e.g. prime checking)
- Adding a graphical user interface (GUI)
- Improving input parsing and validation
- Supporting floating point operations

- - -

This project was developed as part of the CS50P course and demonstrates the use of functions, loops, types, string-handling, conditional statements, exception handling, modular design, and testing with `pytest`.