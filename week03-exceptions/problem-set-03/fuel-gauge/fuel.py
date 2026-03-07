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