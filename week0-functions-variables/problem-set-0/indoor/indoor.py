'''
In a file called `indoor.py`, implement a program in Python that prompts the user for input and then outputs that same input in
lowercase. Punctuation and whitespace should be outputted unchanged. You’re welcome, but not required, to prompt the user explicitly,
as by passing a `str` of your own as an argument to `input`.
'''

# Ask for input and store it in the text variable
text = input("Enter your indoor voice: ")

# print the output with the formatted style with the function lower() on the variable
print(f"{text.lower()}")
