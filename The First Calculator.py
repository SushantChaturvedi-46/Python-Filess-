print ("~~~~~~~~~~~ The First Calculator ~~~~~~~~~~~") 

num1  = input ("Enter the first number: ") 
num2 = input ("Enter the second number: ") 
Result = input("Enter the operation you want to perform ( +, -, *, / ):") 


if Result == "+":
    print ("The sum of the numbers is", int(num1) + int(num2)) 
if Result == "-": 
    print ("The difference of the numbers is", int(num1) - int(num2)) 
if Result == "*":
    print ("The product of the numbers is", int(num1) * int(num2)) 
if Result == "/":
    print ("The quotient of the numbers is", int(num1) / int(num2)) 

