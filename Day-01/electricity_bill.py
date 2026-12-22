unit=int(input("Enter the number of units consumed: "))
if unit<=100:
    bill=unit*2 
elif unit<=200:
    bill=100*2+(unit-100)*3
else:
    bill=100*2+100*3+(unit-200)*5
print("The electricity bill is: Rs.", bill)