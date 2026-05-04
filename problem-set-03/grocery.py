'''
In `grocery.py`, implement a program that prompts the user for items, one per line, until the user inputs control-d
(which is a common way of ending one’s input to a program). Then output the user’s grocery list in all uppercase, sorted
alphabetically by item, prefixing each line with the number of times the user inputted that item. No need to pluralize the items.
Treat the user’s input case-insensitively.
'''

def main():
    grocery_list()

def grocery_list():
    my_list = {}

    while True:
        try:
            item = input().upper()

            if item in my_list:
                my_list[item] += 1
            else:
                my_list[item] = 1

        except EOFError:
            break

    for k, v in sorted(my_list.items()):
        print(v, k)


if __name__ == "__main__":
    main()