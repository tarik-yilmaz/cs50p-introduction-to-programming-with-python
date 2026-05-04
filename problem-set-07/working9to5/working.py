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

    if prefix1 == "am":
        if am_hour == 12:
            am_hour = 0
    else:
        if am_hour != 12:
            am_hour += 12


    pm_hour = int(pattern.group(4))
    pm_minute = int(pattern.group(5) or "00")
    prefix2 = pattern.group(6).lower()

    if prefix2 == "am":
        if pm_hour == 12:
            pm_hour = 0
    else:
        if pm_hour != 12:
            pm_hour += 12

    return f"{am_hour:02d}:{am_minute:02d} to {pm_hour:02d}:{pm_minute:02d}"



if __name__ == "__main__":
    main()
