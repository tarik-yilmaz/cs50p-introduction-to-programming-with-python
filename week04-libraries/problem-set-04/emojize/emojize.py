# First install the library emoji and import it
import emoji

def main():
    text = input("Input: ")
    # Call the function emojize from the library emoji and set language to alias to support aliases
    # for example :thumbsup: works as well as :thumbs_up:
    print("Output:", emoji.emojize(text, language="alias"))


if __name__ == "__main__":
    main()