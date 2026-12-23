num=int(input("Enter a number for prime check: "))
is_prime=True
for i in range(2, num):
    if num % i == 0:
        is_prime=False
        break
    else:
        is_prime=True   
        
if is_prime:
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")