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