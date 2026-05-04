'''
In `camel.py`, implement a program that prompts the user for the name of a variable in camel case and outputs the corresponding
name in snake case. Assume that the user’s input will indeed be in camel case.
'''

# Prompt for the user for input
text = input("camelCase: ")

# Print resulting cases
print("snake_case: ", end="")

# Iterate through the string for the range of length
for i in range(len(text)):
    # If character is uppercase, print `_` and add the lowercase character at index
    if (text[i].isupper()):
        print("_" + text[i].lower(), end="")
    else:
        # Print the character without modification if lowercase
        print(text[i], end="")