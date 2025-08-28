from vehicle import Vehicle

class Car(Vehicle):
    def go(self):
        return "VRRROOOOOOOOOOOOOOOOOOOOOOOM!!!!!"


if __name__ == "__main__":
    # Create a Car object
    my_car = Car("20 inches", 4)

    # Print attributes
    print("Wheel size:", my_car.wheel_size)
    print("Number of wheels:", my_car.wheel_number)

    # Call methods
    print(my_car.go())            # Overridden method in Car
    print(my_car.fill_up_tank())  # Inherited from Vehicle