a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter +, -, *, or /: ")

if op == "+" or op == "add":
    print(a + b)
elif op == "-" or op == "sub":
    print(a - b)
elif op == "*" or op == "mul":
    print(a * b)
elif op == "/" or op == "div":
    print(a / b)
else:
    print("Invalid operator")

