# Print "hello, world"
print("hello, world")

# Ask the user for their name
name = input("What's your name? ")

# Print "hello" and the name with a space
print("hello " + name)

# Also does the same
print("hello", name)

# To stop the print function from printing a newline
# Now we have the output of the second print in the same line
print("hello, " + name, end="")
print("This is on the same line")

# To use formatted string, place the character f before the string
# and use curly braces for the variable
print(f"hello, {name}")

"""
String functions
"""


nameWithSpace = input("Enter your name with spaces before and after your name: ")

# Remove whitespace from str
nameWithSpace = name.strip()

print(f"hello, {name}")

# Capitalize user's name
nameWithSpace = nameWithSpace.capitalize()

print(f"hello {name}")

# Remove whitespace from str and capitalize the first letter of every word in the string
senctence = input("Enter a sentence with lowercase letters and spaces before and after the sentence: ")

sentence = senctence.strip().title()

print(f"Your senctence as a title: {sentence}")

# Also possible
# sentence =  input("Enter a sentence with lowercase letters and spaces before and after the sentence: ").strip().title()

# Split user's name into first name and last name
firstAndlastName = input("Enter your first and last name, separated with a space: " )
first, last = firstAndlastName.split(" ")
print(f"hello, {first}")
print(f"hello, {last}")

