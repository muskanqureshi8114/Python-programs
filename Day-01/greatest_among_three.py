num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter third number: "))
if (num1>num2) and (num1>num3):
    print("The greatest number is:",num1)
elif (num2>num1) and (num2>num3):
    print("The greatest number is:",num2)
elif (num3>num1) and (num3>num2):
    print("The greatest number is:",num3)
elif (num1==num2) and (num1==num3):
    print("All numbers are equal.") 
elif (num1==num2) and (num1>num3):
    print(num1,"and",num2,"are equal and greater than",num3)
elif (num1==num3) and (num1>num2):
    print(num1,"and",num3,"are equal and greater than",num2)
elif (num2==num3) and (num2>num1):
    print(num2,"and",num3,"are equal and greater than",num1)
else:
    print("Invalid input.")