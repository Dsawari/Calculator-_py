def add (a,b):
    return a + b
def subtract (a,b):
    return a - b 
def multiply (a,b):
    return a * b 
def divide (a,b):
    return a / b if b != 0 else 'Error: /0'
def exponentiate (a,b):
    return a ** b

num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))
oper = input("enter operation:")

if oper == '+':
    print(num1, "+", num2, "=", add(num1,num2))

elif oper == '-': 
    print(num1, "-", num2, "=", subtract(num1,num2))

elif oper == '*':
    print(num1, "*", num2, "=", multiply(num1,num2)) 

elif oper == "/":
    print(num1, "/", num2, "=", divide(num1,num2))

elif oper == '**':
    print(num1, "**", num2, "=", exponentiate(num1,num2))

else:
    print('Invalid Input')


