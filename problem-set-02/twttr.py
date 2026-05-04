'''
When texting or tweeting, it’s not uncommon to shorten words to save time or space, as by omitting vowels, much like
Twitter was originally called *twttr*. In `twttr.py`, implement a program that prompts the user for a `str` of text and
then outputs that same text but with all vowels (`A`, `E`, `I`, `O`, and `U`) omitted, whether inputted in uppercase or lowercase.
'''

# Prompt the user for input
text = input("Input: ")

# List for vocals
vocals = ["a", "e", "i", "o", "u"]

# Initialize newText
newText = ""

# Iterate through user input and check if the character is not in vocals
# If not build the newText string with the character
# Note: the character is converted to lowercase in the if statement, but not in the building phase
for i in range(len(text)):
    if (text[i].lower() not in vocals):
        newText += text[i]

# Output the newText string
print(f"Output: {newText}")