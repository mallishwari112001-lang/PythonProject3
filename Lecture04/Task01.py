import random
n = int(input("How many dice do you want to roll?: "))
total = 0
for i in range(n):
    number = random.randint(1, 6)
    print("Dice:", number)
    total = total + number
print("Sum of dice:", total)
