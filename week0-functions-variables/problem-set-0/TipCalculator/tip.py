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