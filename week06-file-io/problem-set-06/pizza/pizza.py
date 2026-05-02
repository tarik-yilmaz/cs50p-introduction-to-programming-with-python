'''
In a file called pizza.py, implement a program that expects exactly one command-line argument, the name (or path) of a
CSV file in Pinocchio’s format, and outputs a table formatted as ASCII art using tabulate,
a package on PyPI at pypi.org/final-project/tabulate. Format the table using the library’s grid format. If the user does not
specify exactly one command-line argument, or if the specified file’s name does not end in .csv, or if the specified file
does not exist, the program should instead exit via sys.exit.

Hints
Recall that the csv module comes with quite a few methods, per docs.python.org/3/library/csv.html, among which are reader,
per docs.python.org/3/library/csv.html#csv.reader, and DictReader, per docs.python.org/3/library/csv.html#csv.DictReader.
Note that open can raise a FileNotFoundError, per docs.python.org/3/library/exceptions.html#FileNotFoundError.
Note that the tabulate package comes with just one function, per pypi.org/final-project/tabulate. You can install the package with:
pip install tabulate
'''

import sys
from tabulate import tabulate

def main():
    if len(sys.argv) < 2:
        print("Too few command-line arguments")
        sys.exit(1)
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        sys.exit(1)
    else:
        read_file(sys.argv[1])


def read_file(file):

    if not file.endswith(".csv"):
        print("Not a CSV file")
        sys.exit(1)


    table = []

    try:
        with open(file, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)

    for line in lines:
        item, price_small, price_large = line.rstrip().split(",")
        table.append([item, price_small, price_large])

    print(tabulate(table[1:], headers=table[0], tablefmt="grid"))


if __name__ == "__main__":
    main()
