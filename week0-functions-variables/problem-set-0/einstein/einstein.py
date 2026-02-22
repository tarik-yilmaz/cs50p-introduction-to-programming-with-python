# Prompt the user for mass in kilogramms and store it as an integer
mass = int(input("Enter mass in kilogramms: "))

# Define speed of light
speedOfLight = 300000000

# Define a function that returns the value of E = mc^2
def joule() :
    return mass * pow(speedOfLight, 2)

# Call and print the function
print(f"{joule()}")