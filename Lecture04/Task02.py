numbers = []
while True:
    num = input("Enter a number : ")
    if num == 5:
        break
    numbers.append(int(num))
    numbers.sort(reverse=True)
    print(numbers[:5])
