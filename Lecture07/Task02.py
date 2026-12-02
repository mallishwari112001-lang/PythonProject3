
class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_of_speed):
        speed = self.current_speed + change_of_speed

        if speed >= self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif speed <= 0:
            self.current_speed = 0
        else:
            self.current_speed = speed


# Main program
car = Car("ABC-123", 160)

car.accelerate(30)
car.accelerate(70)
car.accelerate(50)

print("Current speed:", car.current_speed, "km/h")

car.accelerate(-200)

print("Final speed:", car.current_speed, "km/h")


