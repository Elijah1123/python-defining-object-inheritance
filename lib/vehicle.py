class Vehicle:
    def __init__(self, wheel_size, wheel_number):
        self.wheel_size = wheel_size
        self.wheel_number = wheel_number

    def go(self):
        return "vrrrrrrrooom!"

    def fill_up_tank(self):
        return "filling up!"


# Create a Vehicle object
car = Vehicle("18 inches", 4)

# Print attributes
print("Wheel size:", car.wheel_size)
print("Number of wheels:", car.wheel_number)

# Call methods
print(car.go())
print(car.fill_up_tank())