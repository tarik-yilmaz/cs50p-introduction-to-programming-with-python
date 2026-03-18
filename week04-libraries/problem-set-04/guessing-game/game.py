# Import random library
import random

def main():

    # First try till the user inputs an integer, if not continue to prompt again
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                break

        except ValueError:
            continue


    # assign a random int between 1 and level inclusive (1 <= N <= level)
    number = random.randint(1, level)

    # Game loop: only break if the user is right
    while True:
        try:
            guess = int(input("Guess: "))

        except ValueError:
            continue

        if guess <= 0:
            continue

        if guess == number:
            print("Just right!")
            break
        elif guess < number:
            print("Too small!")
        elif guess > number:
            print("Too large!")


# Call main()
if __name__ == "__main__":
    main()
