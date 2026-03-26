'''
Even so, in a file called lines.py, implement a program that expects exactly one command-line argument, the name (or path) of
a Python file, and outputs the number of lines of code in that file, excluding comments and blank lines. If the user
does not specify exactly one command-line argument, or if the specified file’s name does not end in .py, or if the
specified file does not exist, the program should instead exit via sys.exit.

Assume that any line that starts with #, optionally preceded by whitespace, is a comment. (A docstring should not be
considered a comment.) Assume that any line that only contains whitespace is blank.

Hints
Recall that a str comes with quite a few methods, per docs.python.org/3/library/stdtypes.html#string-methods,
including lstrip and startswith.
Note that open can raise a FileNotFoundError, per docs.python.org/3/library/exceptions.html#FileNotFoundError.
You might find it helpful to test your program on, e.g., some of Week 6’s source code as well as on programs of your own.
'''

import sys

def main():
    if len(sys.argv) < 2:
        print("Too few command-line arguments")
        sys.exit(1)
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        sys.exit(1)
    else:
        file = sys.argv[1]
        print(f"The file has {count_lines(file)} lines")



# Opens a file, reads lines and increments a counter for every line starting without a `#` and returns it
def count_lines(file):
    line_counter = 0

    # Check if file ends with .py
    if not file.endswith(".py"):
        print("Not a Python file")
        sys.exit(1)

    # Try opening file given as a parameter in function
    try:
        with open(file, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)

    # Iterate through every line and increment counter only when it needs the specs
    for line in lines:
        if line.strip() == "":
            continue
        if line.strip().startswith("#"):
            continue

        line_counter += 1

    return line_counter

# Call main()
if __name__ == "__main__":
    main()
