def main():
    # Prompt the user for input
    text = input("Input: ")
    print(shorten(text))



def shorten(word):
    # List for vocals
    vocals = ["a", "e", "i", "o", "u"]

    # Initialize newText
    newText = ""

    # Iterate through user input and check if the character is not in vocals
    # If not build the newText string with the character
    for i in range(len(word)):
        if (word[i].lower() not in vocals):
            newText += word[i]


    # Return the newText string
    return newText

# Call main()
if __name__ == "__main__":
    main()








