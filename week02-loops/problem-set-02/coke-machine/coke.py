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