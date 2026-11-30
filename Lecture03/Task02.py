while True:
    inches = float(input("Enter inches (negative number to stop): "))
    if inches < 0:
        break
    centimeters = inches * 2.54
    print("Centimeters:", centimeters)
