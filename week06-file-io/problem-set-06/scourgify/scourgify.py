'''
In a file called scourgify.py, implement a program that:

Expects the user to provide two command-line arguments:
the name of an existing CSV file to read as input, whose columns are assumed to be, in order, name and house, and
the name of a new CSV to write as output, whose columns should be, in order, first, last, and house.
Converts that input to that output, splitting each name into a first name and last name. Assume that each
student will have both a first name and last name.
If the user does not provide exactly two command-line arguments, or if the first cannot be read, the program should
exit via sys.exit with an error message.

Hints
Note that csv module comes with quite a few methods, per docs.python.org/3/library/csv.html, among which are DictReader,
per docs.python.org/3/library/csv.html#csv.DictReader and DictWriter, per docs.python.org/3/library/csv.html#csv.DictWriter.
Note that you can tell a DictWriter to write its fieldnames to a file using writeheader with no arguments,
per docs.python.org/3/library/csv.html#csv.DictWriter.writeheader.

Be sure to run wget https://cs50.harvard.edu/python/2022/psets/6/scourgify/before.csv
'''

import sys, csv

def main():
    if len(sys.argv) != 3:

        if len(sys.argv) < 3:
            print("Too few command-line arguments")
        else:
            print("Too many command-line arguments")
        sys.exit(1)

    read_file(sys.argv[1], sys.argv[2])


def read_file(input_file, output_file):

    # Create empty list of students
    students =[]

    # Try opening the input file
    try:
        with open(input_file, 'r', newline="") as infile:
            reader = csv.DictReader(infile)

            # Split the names and assign it to variables
            for row in reader:
                last, first = row["name"].split(", ")
                # Add it to the list
                students.append({
                    "first": first,
                    "last": last,
                    "house": row["house"]
                })

    except FileNotFoundError:
        print("Could not read {input_file}")
        sys.exit(1)

    # Write new csv file using DictWriter
    with open(output_file, "w", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()

        # Loop and write
        for student in students:
            writer.writerow(student)


# Call main()
if __name__ == "__main__":
    main()
