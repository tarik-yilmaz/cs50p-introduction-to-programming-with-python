'''
In a file called working.py, implement a function called `convert` that expects a `str` in any of the 12-hour formats below and returns
the corresponding `str` in 24-hour format (i.e., `9:00` to `17:00`). Expect that `AM` and `PM` will be capitalized (with no periods therein)
and that there will be a space before each. Assume that these times are representative of actual times, not necessarily 9:00 AM and 5:00 PM specifically.

Raise a `ValueError` instead if the input to `convert` is not in either of those formats or if either time is invalid (e.g., `12:60 AM`, `13:00 PM`, etc.).
But do not assume that someone’s hours will start ante meridiem and end post meridiem; someone might work late and even long hours (e.g., `5:00 PM` to `9:00 AM`).
'''

import re

def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = re.search(r"^(1[0-2]|[0-9]):?([0-5][0-9])? (am|pm) to (1[0-2]|[0-9]):?([0-5][0-9])? (am|pm)$", s, re.IGNORECASE)

    if not pattern:
        raise ValueError


    am_hour = int(pattern.group(1))
    am_minute = int(pattern.group(2) or "00")
    prefix1 = pattern.group(3).lower()

    if am_hour == 12:
        am_hour = 0


    pm_hour = int(pattern.group(4))
    pm_minute = int(pattern.group(5) or "00")
    prefix2 = pattern.group(6).lower()

    if pm_hour != 12:
        pm_hour += 12





    return f"{am_hour:02d}:{am_minute:02d} to {pm_hour:02d}:{pm_minute:02d}"



if __name__ == "__main__":
    main()
