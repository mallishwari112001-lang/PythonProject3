num = int(input("Enter a number: "))
i = 2
while i < num:
    if num % i == 0:
        print("Not a prime number")
        break
    i = i + 1
else:
    if num > 1:
        print("Prime number")
    else:
        print("Not a prime number")
