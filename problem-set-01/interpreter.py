'''
In a file called `interpreter.py`, implement a program that prompts the user for an arithmetic expression and then calculates and outputs the result as a floating-point value formatted to one decimal place. Assume that the user’s input will be formatted as `x y z`, with one space between `x` and `y` and one space between `y` and `z`, wherein:

- `x` is an integer
- `y` is `+`, `-`, `*`, or `/`
- `z` is an integer

For instance, if the user inputs `1 + 1`, your program should output `2.0`. Assume that, if `y` is `/`, then `z` will not be `0`.
'''

expression = input("Expression: ")
x , y, z  = expression.split(" ")
x = float(x)
z = float(z)

if y == '+':
    addition = x + z
    print(f"{addition:.1f}")
elif y == '-':
    minus = x - z
    print(f"{minus:.1f}")
elif y == '*':
    times = x * z
    print(f"{times:.1f}")
elif y == '/':
    division = x / z
    print(f"{division:.1f}")