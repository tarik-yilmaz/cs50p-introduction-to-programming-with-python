from pyfiglet import Figlet
figlet = Figlet()

import random
import sys

def main():

    # If no arguments are provided, use a random font
    # Notice the length of argv[0] (only the program call) is 1
    if len(sys.argv) == 1:
        font = random.choice(figlet.getFonts())

    # If argv == 3 e.g figlet.py -f slant
    elif len(sys.argv) == 3:
        # Check second argument is valid
        if sys.argv[1] != "-f" and sys.argv[1] != "--font":
            print("Invalid usage")
            sys.exit(1)

        # Set the last argument as font name
        font = sys.argv[2]

        # Check if the font is in library
        if font not in figlet.getFonts():
            print("Invalid usage")
            sys.exit(1)

    # And exit in any other case
    else:
        print("Invalid usage")
        sys.exit(1)

    # Set the font as explained in docs
    figlet.setFont(font=font)

    # Read the input after all checks
    text = input("Input: ")

    # Print output starting with a newline and without separators even it is not necessary in this case
    print(f"\n{figlet.renderText(text)}", sep="")


if __name__ == "__main__":
    main()
