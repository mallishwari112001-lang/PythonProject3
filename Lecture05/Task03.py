airports = {}

while True:
    print("1. Add airport")
    print("2. Search airport")
    print("3. Quit")

    choice = input("Enter choice: ")

    if choice == "1":
        code = input("Enter ICAO code: ")
        name = input("Enter airport name: ")
        airports[code] = name
        print("Airport saved!")

    elif choice == "2":
        code = input("Enter ICAO code: ")
        if code in airports:
            print(airports[code])
        else:
            print("Airport not found")

    elif choice == "3":
        break
