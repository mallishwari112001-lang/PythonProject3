def gallons_to_liters(gallons):
    liters = gallons * 3.785
    return liters


def main():
    gallons = float(input("Enter gallons (negative to quit): "))

    while gallons >= 0:
        liters = gallons_to_liters(gallons)
        print("Liters:", round(liters, 2))

        gallons = float(input("Enter gallons (negative to quit): "))


main()