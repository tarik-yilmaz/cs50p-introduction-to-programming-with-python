'''
In `emojize.py`, implement a program that prompts the user for a `str` in English and then outputs the “emojized” version
of that `str`, converting any codes (or aliases) therein to their corresponding emoji.
'''

# First install the library emoji and import it
import emoji

def main():
    text = input("Input: ")
    # Call the function emojize from the library emoji and set language to alias to support aliases
    # for example :thumbsup: works as well as :thumbs_up:
    print("Output:", emoji.emojize(text, language="alias"))


if __name__ == "__main__":
    main()