"""
In a file called seasons.py, implement a program that prompts the user for their date of birth in YYYY-MM-DD format and
then sings prints how old they are in minutes, rounded to the nearest integer, using English words instead of numerals,
just like the song from Rent, without any and between words.
"""
import datetime as dt
import inflect
import sys

p = inflect.engine()

def main():
    birth_day = input("Date of Birth: ")
    print(convert_date(check_date(birth_day)))


def check_date(user_input):

    try:
        return dt.date.fromisoformat(user_input)

    except ValueError:
        print("Invalid date")
        sys.exit(1)


def convert_date(date):
    today = dt.date.today()
    difference = today - date
    minutes = difference.days * 24 * 60


    words = p.number_to_words(minutes, andword="")
    return words.capitalize() + " minutes"



if __name__ == "__main__":
    main()
