'''
In `professor.py`, implement a program that:

- Prompts the user for a level, `n`. If the user does not input `1`, `2`, or `3`, the program should prompt again.
- Randomly generates ten (10) math problems formatted as `X + Y =`, wherein each of `X` and `Y` is a non-negative integer
with `n` digits. No need to support operations other than addition (`+`).

> **Note:** The order in which you generate `x` and `y` matters. Your program should generate random numbers in `x, y` pairs
to simulate generating one math question at a time (e.g., `x0` with `y0`, `x1` with `y1`, and so on).

- Prompts the user to solve each of those problems. If an answer is not correct (or not even a number), the program should
output `EEE` and prompt the user again, allowing the user up to three tries in total for that problem. If the user has still not
answered correctly after three tries, the program should output the correct answer.
- The program should ultimately output the user’s score: the number of correct answers out of 10.

Structure your program as follows, wherein `get_level` prompts (and, if need be, re-prompts) the user for a level and
returns `1`, `2`, or `3`, and `generate_integer` returns a single randomly generated non-negative integer with `level`
digits or raises a `ValueError` if `level` is not `1`, `2`, or `3`:
'''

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
