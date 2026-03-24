'''
 `dollars_to_float`, which should accept a `str` as input (formatted as `$##.##`, wherein each `#` is a decimal digit),
remove the leading `$`, and return the amount as a `float`. For instance, given `$50.00` as input, it should return `50.0`.
- `percent_to_float`, which should accept a `str` as input (formatted as `##%`, wherein each `#` is a decimal digit),
remove the trailing `%`, and return the percentage as a `float`. For instance, given `15%` as input, it should return `0.15`.

Assume that the user will input values in the expected formats.
'''

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

# First replace "$" with "nothing" and return argument as a float
def dollars_to_float(d):
    d = d.replace("$", "")
    return float(d)

# First replace "$" with "nothing" and return argument as a float divided by 100
def percent_to_float(p):
    p = p.replace("%", "")
    return float(p) / 100


main()