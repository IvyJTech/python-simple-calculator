# Defining the operation functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error! Division by zero."

operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}

# To put input
num1 = float(input("Enter the first number: "))
operation = input("Enter the operation (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

# How  the calculation will be performed 
if operation in operations:
    result = operations[operation](num1, num2)
else:
    result = "Invalid operation entered."

# This will display the result
print(f"\nResult: {num1} {operation} {num2} = {result}")