'''
In a file called `einstein.py`, implement a program in Python that prompts the user for mass as an integer (in kilograms) and
then outputs the equivalent number of Joules as an integer. Assume that the user will input an integer.
'''

# Prompt the user for mass in kilogramms and store it as an integer
mass = int(input("Enter mass in kilogramms: "))

# Define speed of light
speedOfLight = 300000000

# Define a function that returns the value of E = mc^2
def joule() :
    return mass * pow(speedOfLight, 2)

# Call and print the function
print(f"{joule()}")