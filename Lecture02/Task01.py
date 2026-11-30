length = float(input("How long is the zander (in cm)? :"))

if length < 42:
    print("Release the fish back into the lake.")
    print(f"The fish is {42 - length} cm short of the legal size limit.")
else:
    print("You can keep the fish.")