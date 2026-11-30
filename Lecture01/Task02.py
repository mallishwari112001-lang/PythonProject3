import math                                                       #  radius ** 2 – Calculates the radius squared.
radius = float(input("Enter the radius of the circle:"))          # :.2f – Prints the area with exactly two decimal place
area = math.pi * radius * radius
print(f"The area of the circle is {area:.2f}")
