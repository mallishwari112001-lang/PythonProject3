import random

def roll_dice():
    number = random.randint(1, 6)
    return number


while True:
    dice = roll_dice()
    print(dice)

    if dice == 6:
        break