def main():
    cashier()


def cashier():
    menu = {
        "Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Quesadilla": 9.50,
        "Taco": 3.00,
        "Tortilla Salad": 8.00
    }

    # Initialize total to 0
    total_amount = 0

    # Prompt the user for input till the user presses ctrl + d
    while True:
        try:
            order = input("Item: ").title()

            if order in menu:
                total_amount += float(menu[order])
                print(f"Total: ${total_amount:.2f}")
        except EOFError:
            break


if __name__ == "__main__":
    main()


