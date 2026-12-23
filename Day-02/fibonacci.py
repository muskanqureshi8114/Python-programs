num=int(input("Enter a number to generate Fibonacci series: "))
a=0
b=1
print("Fibonacci series up to",num,":")
for i in range(num):
    print(a,end=" ")
    c=a+b
    a=b
    b=c 

    