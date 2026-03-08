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

                # Raise error if month and day are out of bounds
                if not(1 <= month <= 12 and 1 <= day <= 31):
                    raise ValueError

                print(f"{year}-{month:02}-{day:02}")
                break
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

                if not (1 <= month <= 12 and 1 <= day <= 31):
                    raise ValueError

                print(f"{year}-{month:02}-{day:02}")
                break
            except ValueError:
                print("Input format should be MM/DD/YYYY or Month DD, YYYY!")
                continue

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