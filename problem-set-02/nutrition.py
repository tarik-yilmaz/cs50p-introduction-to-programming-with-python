'''
In `nutrition.py`, implement a program that prompts consumers users to input a fruit (case-insensitively) and then outputs
the number of calories in one portion of that fruit, per the FDA’s poster for fruits, which is also available as text.
Capitalization aside, assume that users will input fruits exactly as written in the poster (e.g., strawberries, not strawberry).
Ignore any input that isn’t a fruit.
'''

# Main function for program
def main():
    # Define dictionary with calories as keys
    dictionary = {
        "apple": 130, "avocado": 50, "banana": 110, "cantaloupe": 50, "grapefruit": 60,
        "grapes": 90, "honeydew": 50, "kiwifruit": 90, "lemon": 15, "lime": 20,
        "nectarine": 60, "orange": 80, "peach": 60, "pear": 100, "pineapple": 50,
        "plums": 70, "strawberries": 50, "sweet cherries": 100, "tangerine": 50, "watermelon": 80
    }

    # Prompt user input and save it in variable
    fruit = input("Item: ").lower()

    # Check if input is in dictionary and print it
    if fruit in dictionary:
        print(f"Calories: {dictionary[fruit]}")
    else:
        return

# Call function
main()