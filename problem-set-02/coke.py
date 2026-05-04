'''
Suppose that a machine sells bottles of Coca-Cola (Coke) for `50` cents and only accepts coins in these denominations:
`25` cents, `10` cents, and `5` cents.

In `coke.py`, implement a program that prompts the user to insert a coin, one at a time, each time informing the user
of the amount due. Once the user has inputted at least `50` cents, output how many cents in change the user is owed.
Assume that the user will only input integers, and ignore any integer that isn’t an accepted denomination.
'''

# Create variable for initial amount
initial_amount = 50

# Create a while loop for repeating prompts
while initial_amount > 0:
    print(f"Amount due: {initial_amount}")
    amount = int(input("Insert Coin: "))

    # If amount is equal to one of the accepted coins, reduce the initial amount by amount
    if (amount == 50 or amount == 25 or amount == 10 or amount == 5):
        initial_amount -= amount

# Print change after the while loop with a negative sign to lose the minus sign
print(f"Change Owed: {-initial_amount}")