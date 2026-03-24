'''
In `figlet.py`, implement a program that:

- Expects zero or two command-line arguments:
  - Zero if the user would like to output text in a random font.
  - Two if the user would like to output text in a specific font, in which case the first of the two should be `-f` or `--font`, and the second of the two should be the name of the font.
- Prompts the user for a `str` of text.
- Outputs that text in the desired font.
- If the user provides two command-line arguments and the first is not `-f` or `--font` or the second is not the name of a font, the program should exit via `sys.exit` with an error message.
'''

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
