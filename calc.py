# Simple python calc

def add(x, y):
    return x+y

def sub(x, y):
    return x-y

def multiply(x, y):
    return x*y

def divide(x, y):
    if y == 0:
        print('Error: Division by 0 isnt allowed!')
    else:
        return x/y

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("1: Sumation, 2: Difference, 3: Product, 4: Quotient")

operation = input("Select an Arithmetic Operation(1/2/3/4): ")

if (operation == '1'):
    print(f"The Sum will be : {add(x, y)}")
elif (operation == '2' ):
    print(f"The Diff will be : {sub(x, y)}")
elif (operation == '3' ):
    print(f"The Product will be : {multiply(x, y)}")
elif (operation == '4'):
    print(f"The Quotient will be : {divide(x, y)}")
else:
    print("Unexpected Operation")