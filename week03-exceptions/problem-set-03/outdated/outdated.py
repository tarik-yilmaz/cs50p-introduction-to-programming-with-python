'''
In `outdated.py`, implement a program that prompts the user for a date, anno Domini, in month-day-year order, formatted
like `9/8/1636` or `September 8, 1636`, wherein the month in the latter might be any of the values in the list below:

[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

Then output that same date in `YYYY-MM-DD` format. If the user’s input is not a valid date in either format, prompt the user again.
Assume that every month has no more than 31 days; no need to validate whether a month has 28, 29, 30, or 31 days.
'''

def main():
    date()


def date():
    while True:
        # Prompt the user for input and clear whitespaces
        prompt = input("Date: ").strip()

        # Find returns -1 if "/" isn't found
        if prompt.find("/") != -1:

            try:
                month, day, year = prompt.split("/")
                month, day, year = int(month), int (day), int(year)

            except ValueError:
                print("Input format should be MM/DD/YYYY or Month DD, YYYY!")
                continue
        else:
            try:
                # Split first till comma so we get 2 parts with part 1 containing month and day and part 2 with year
                month_and_day, year = prompt.split(",")

                # Get rid of whitespaces
                month_and_day = month_and_day.strip()
                year = year.strip()

                # Split the first half in month and day and use the function to convert month to an integer
                # Also declare day and year as an integer to user the formatting with leading zeroes in print()
                month, day = month_and_day.split()
                month = month_converter(month.title())
                day = int(day)
                year =  int(year)

            except ValueError:
                print("Input format should be MM/DD/YYYY or Month DD, YYYY!")
                continue

        # Prompt the user again if month and day are out of bounds
        if not (1 <= month <= 12 and 1 <= day <= 31):
            continue

        # Print the conversion
        print(f"{year}-{month:02}-{day:02}")
        break

# Function for converting month to an integer using index + 1, bcs indices starts always at 0
def month_converter(month):
    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    return months.index(month) + 1


if __name__ == "__main__":
    main()