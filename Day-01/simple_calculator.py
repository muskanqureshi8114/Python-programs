num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
operator=input("Enter an operator (+, -, *, /, %): ")
if operator=='+':
    print(num1,"+",num2,"=",num1+num2)
elif operator=='-':
    print(num1,"-",num2,"=",num1-num2)
elif operator=='*':
    print(num1,"*",num2,"=",num1*num2)
elif operator=='/':
    if num2!=0:
        print(num1,"/",num2,"=",num1/num2)
    else:
        print("Error: Division by zero is not allowed.")
elif operator=='%':
    if num2!=0:
        print(num1,"%",num2,"=",num1%num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operator. Please use +, -, *, /, or %.")