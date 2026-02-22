# Prompt the user for some input and save it in the variable text
text = input("Enter some text with an emoticon: ")

# Define the function convert with the string methods replace()
def convert(textToConvert):
     print(f"{textToConvert.replace(":)", "🙂").replace(":(", "🙁")}")

# Call the defined function
convert(text)
