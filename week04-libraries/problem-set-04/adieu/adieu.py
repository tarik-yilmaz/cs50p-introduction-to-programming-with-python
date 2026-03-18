# Import the inflect library
import inflect
p = inflect.engine()


def main():

    # Declare an empty list
    names = []

    while True:
        try:

            # Save input to variable
            name = input("Name: ")

            # Add name at the back of the list
            names.append(name)

        # Stopping the program with e.g. ctrl + D
        except EOFError:
            # Print a newline so wie don't have "Name:" at the beginning of the output
            print()
            break


    # Print output using the function join from inflect which
    print(f"Adieu, adieu, to {p.join(names)}")


# Call main()
if __name__ == "__main__":
    main()
