'''
An IPv4 address is a numeric identifier that a device (or, on TV, hacker) uses to communicate on the internet, akin to a postal
address in the real world, typically formatted in dot-decimal notation as `#.#.#.#`. But each `#` should be a number between `0` and `255`, inclusive.
Suffice it to say `275` is not in that range! If only NUMB3RS had validated the address in that scene!

In a file called `numb3rs.py`, implement a function called `validate` that expects an IPv4 address as input as a `str` and
then returns `True` or `False`, respectively, if that input is a valid IPv4 address or not.

Structure `numb3rs.py` as follows, wherein you’re welcome to modify `main` and/or implement other functions as you see fit,
but you may not import any other libraries. You’re welcome, but not required, to use `re` and/or `sys`.

Either before or after you implement `validate` in `numb3rs.py`, additionally implement, in a file called `test_numb3rs.py`,
two or more functions that collectively test your implementation of validate thoroughly, each of whose names should
begin with `test_` so that you can execute your tests with:

pytest test_numb3rs.py
'''


import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # Search for pattern as shown in the short `Capture Groups`
    pattern = re.search(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", ip)

    # Check if pattern return True
    if not pattern:
        return False

    # Iterate through the string
    for n in ip.split("."):

        # Safeguard to eliminate trailing zeroes for example "000", "01" and so forth
        if len(n) > 1 and n.startswith("0"):
            return False

        # Convert to int and check range
        if int(n) < 0 or int(n) > 255:
            return False

    return True

if __name__ == "__main__":
    main()
