import random

def main():
    # Declare variables and set as
    correct_answer = 0
    problem_counter = 10

    level = get_level()

    while problem_counter > 0:

        tries_counter = 0

        # Generate random numbers and solution
        rand_X = generate_integer(level)
        rand_Y = generate_integer(level)
        solution = rand_X + rand_Y


        while tries_counter < 3:
            try:
                answer = int(input(f"{rand_X} + {rand_Y} = "))
                if answer == solution:
                    correct_answer += 1
                    break
                else:
                    print("EEE")
                    tries_counter += 1
            except ValueError:
                print("EEE")
                tries_counter += 1

        if tries_counter == 3:
                print(f"{rand_X} + {rand_Y} = {solution}")

        problem_counter -= 1

    print(f"Score: {correct_answer}")

# Function returning level based on input
def get_level():
    while True:
        try:

            lev = int(input("Level: "))
            if lev in [1, 2, 3]:
                return lev
        except ValueError:
            continue


# Function for creating random integers based on input
def generate_integer(level):
    if level == 1:
        random_number = random.randint(0, 9)
    elif level == 2:
        random_number = random.randint(10, 99)
    elif level == 3:
        random_number = random.randint(100, 999)

    return random_number


# Call main()
if __name__ == "__main__":
    main()
