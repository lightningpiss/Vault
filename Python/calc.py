print("Welcome to PyCalc")
fNum = float(input("Enter first number: "))
sNum = float(input("Enter second number: "))
Operation = input("Enter operation ( +, -, /,*): ")
if Operation == "+":
    print(fNum + sNum)
elif Operation == "-":
    print(fNum - sNum)
elif Operation == "/":
    if sNum == 0:
        print("Invalid number.")
    else:
        print(fNum / sNum)
elif Operation == "*":
    print(fNum * sNum)
else:
    print("Invalid operation.")
exit()


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: can't divide by zero!"
    return a / b


def calculator():
    print("Simple Calculator")
    a = float(input("First number: "))
    op = input("Operator (+, -, *, /): ")
    b = float(input("Second number: "))

    if op == "+":
        result = add(a, b)
    elif op == "-":
        result = subtract(a, b)
    elif op == "*":
        result = multiply(a, b)
    elif op == "/":
        result = divide(a, b)
    else:
        result = "Unknown operator!"

    print(f"Result: {result}")


calculator()


