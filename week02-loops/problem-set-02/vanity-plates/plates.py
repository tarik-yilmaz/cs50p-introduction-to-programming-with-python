def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Check if length is between 2 and 6
    if (len(s) < 2 or len(s) > 6):
        return False

    # Check if first two characters are letters
    if not s[:2].isalpha():
        return False

    # Check if the whole string is alphanumeric
    if not s.isalnum():
        return False

    # Iterate through the string and if we encounter a number, it can't be 0
    # and the rest must be consisting of numbers
    for i in range(len(s)):
        if s[i].isdigit():
            if s[i] == '0':
                return False
            if not s[i:].isdigit():
                return False
            break

    return True


main()