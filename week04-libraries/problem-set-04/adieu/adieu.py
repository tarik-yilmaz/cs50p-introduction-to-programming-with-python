'''
In `adieu.py`, implement a program that prompts the user for names, one per line, until the user inputs control-d.
Assume that the user will input at least one name. Then bid adieu to those names, separating two names with one `and`,
three names with two commas and one `and`, and *n* names with *n − 1* commas and one `and`, as in the below:

- `Adieu, adieu, to Liesl`
- `Adieu, adieu, to Liesl and Friedrich`
- `Adieu, adieu, to Liesl, Friedrich, and Louisa`
- `Adieu, adieu, to Liesl, Friedrich, Louisa, and Kurt`
- `Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, and Brigitta`
- `Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, Brigitta, and Marta`
- `Adieu, adieu, to Liesl, Friedrich, Louisa, Kurt, Brigitta, Marta, and Gretl`
'''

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
