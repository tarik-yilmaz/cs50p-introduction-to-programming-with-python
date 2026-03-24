'''
In `fuel.py`, implement a program that prompts the user for a fraction, formatted as `X/Y`, wherein `X` is a non-negative
integer and `Y` is a positive integer, and then outputs, as a percentage rounded to the nearest integer, how much fuel
is in the tank. If, though, 1% or less remains, output `E` instead to indicate that the tank is essentially empty.
And if 99% or more remains, output `F` instead to indicate that the tank is essentially full.

If, though, `X` or `Y` is not an integer, `X` is greater than `Y`, or `Y` is `0`, instead prompt the user again.
(It is not necessary for `Y` to be `4`.) Be sure to catch any exceptions like `ValueError` or `ZeroDivisionError`.
'''

# Initialize loop
while True:
    fraction = input("Fraction: ")

    # Try block
    try:
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)

        if y == 0:
            raise ZeroDivisionError

        if x > y:
            raise ValueError

        if x < 0 or y < 0:
            raise ValueError

        # Convert input to percentage
        percentage_output = x / y * 100

    # Catch exceptions and output messages
    except ValueError:
        print("Invalid fraction!")
        continue
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        continue

    # Logic for output
    if percentage_output <= 1:
        print("E")
    elif percentage_output >= 99:
        print("F")
    else:
        print(f"{round(percentage_output)}%")
    break