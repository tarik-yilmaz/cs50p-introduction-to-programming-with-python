'''
In `meal.py`, implement a program that prompts the user for a time and outputs whether it’s breakfast time, lunch time,
or dinner time. If it’s not time for a meal, don’t output anything at all. Assume that the user’s input will be formatted
in 24-hour time as `#:##` or `##:##`. And assume that each meal’s time range is inclusive. For instance, whether
it’s `7:00`, `7:01`, `7:59`, or `8:00`, or anytime in between, it’s time for breakfast.

Structure your program per the below, wherein `convert` is a function (that can be called by `main`) that converts
`time`, a `str` in 24-hour format, to the corresponding number of hours as a `float`. For instance, given a time
like `"7:30"` (i.e., 7 hours and 30 minutes), `convert` should return `7.5` (i.e., 7.5 hours).
'''

def main():
    # Read input, make it case-insensitive and remove whitespaces before and after string
    time = input("What time is it? ").lower().strip()

    # Call convert function and assign the result to `time` variable
    time = convert(time)

    # if/elif statements to print the desired meal times
    if (time >= 7 and time <= 8):
        print("breakfast time")
    elif (time >= 12 and time <= 13):
        print("lunch time")
    elif(time >= 18 and time <= 19):
        print("dinner time")


def convert(time):
    # Handle cases with a.m. and p.m.
    if (time.endswith("a.m.") or time.endswith("p.m.")):
        # Get the index of the first '.'
        index = time.find(".")

        # Strip the time of the suffix (needed for converting to float)
        # and assign it to a new variable
        # Go back index - 2, for example: 07:00 a.m. -> is then 07:00
        newTime = time[:index - 2]

        # Split time with ':' separator
        hours, minutes = newTime.split(":")
        hours = float(hours)
        minutes = float(minutes)

        if (time.endswith("a.m.")):
            # Handle edge case of 12:00 a.m. -> 00:00
            if (hours == 12):
                hours = 0
            else:
                calculatedTime = (hours * 60 + minutes) / 60

        elif (time.endswith("p.m.")):
            # Handle edge cases 12:00 p.m. stays 12:00
            if (hours == 12):
                calculatedTime = hours + minutes / 60
            else:
                calculatedTime = (hours + 12 ) + minutes / 60
    else:
        # Conversions without suffix
        hours, minutes = time.split(":")
        hours = float(hours)
        minutes = float(minutes)
        calculatedTime = (hours * 60 + minutes) / 60

    return calculatedTime

if __name__ == "__main__":
    main()