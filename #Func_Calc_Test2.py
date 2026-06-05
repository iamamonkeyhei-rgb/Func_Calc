#Func_Calc_Test2

def add(a,b):
    sum = a + b
    return sum

def subtract(a,b):
    difference = a - b
    return difference

def multiply(a,b):
    product = a * b
    return product

def divide(a,b):
    quotient = a/b
    return quotient

try:

    print("Welcome to Function Calculator")
    c = int(input("Type 1 for addition\n     2 for subtraction\n     3 for multiplication\n     4 for division\n     "))
    n1 = float(input("Enter the first number: "))
    n2 = float(input("Enter the second number: "))

    if c == 1:
        print("The sum of the two numbers are:",add(n1,n2))
    elif c == 2:
        print("The difference of the two numbers are:",subtract(n1,n2))
    elif c == 3:
        print("The product of the two numbers are:",multiply(n1,n2))
    elif c == 4:
        print("The quotient of the two numbers are:",divide(n1,n2))
    else:
        print("Give either 1,2,3 or 4")

except ZeroDivisionError:
    print("Please don't try to divide by zero")
except ValueError:
    print("Please give a valid input")