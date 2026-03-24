'''
In a file called `playback.py`, implement a program in Python that prompts the user for input and then outputs that same
input, replacing each space with `...` (i.e., three periods).

'''

# Prompt the user for some text
text = input("Enter some text: ")

# Use the string method replace() to replace spaces with 3 dots
print(f"{text.replace(" ", "...")}")