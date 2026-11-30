numbers = []
while True:
  user_input = input("please enter a number:")
  if user_input=="":
    break
  numbers.append(float(user_input))
if numbers:
  print(f"Smallest : {min(numbers)}")
  print(f"Largest : {max(numbers)}")
else:
  print("No numbers were printed")
