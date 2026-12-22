side1=int(input("Enter the length of first side: "))
side2=int(input("Enter the length of second side: "))
side3=int(input("Enter the length of third side: "))
if (side1+side2>side3) and (side2+side3>side1) and (side1+side3>side2):
    print("The given sides can form a triangle.")
else:
    print("The given sides cannot form a triangle.")