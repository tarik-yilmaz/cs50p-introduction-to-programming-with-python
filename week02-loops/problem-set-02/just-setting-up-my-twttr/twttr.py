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