import math

i = 1
while i == 1:
    A = float(input("Enter first number: "))
    B = float(input("Enter second number: "))
    Sum = A + B
    Multi = A * B
    Di = A / B
    Mi = A - B
    Po = A ** B

    l = input("What do you want? Multiply / Add / Divide / Minus / Power / Square root / Log or All: ").lower()

    if l == "multiply":
        print("Multiply =", Multi)
    elif l == "power":
        print("Power =", Po)
    elif l == "add":
        print("Sum =", Sum)
    elif l == "square root":
        print("Square root of first number =", math.sqrt(A))
        print("Square root of second number =", math.sqrt(B))
    elif l == "minus":
        print("Minus =", Mi)
    elif l == "divide":
        print("Division =", Di)
    elif l == "log":
        print("Log of first number =", math.log(A))
        print("Log of second number =", math.log(B))
    elif l == "all":
        print("Multiply =", Multi)
        print("Sum =", Sum)
        print("Minus =", Mi)
        print("Division =", Di)
        print("Power =", Po)
        print("Square root of first number =", math.sqrt(A))
        print("Square root of second number =", math.sqrt(B))
        print("Log of first number =", math.log(A))
        print("Log of second number =", math.log(B))
    else:
        print("Invalid input! Please type Multiply, Add, Divide, Minus, Power, Square root, Log or All.")

    i = int(input("For again press 1, for exit press 0: "))