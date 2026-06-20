class Car:
    def __init__(self, year_model, make):
        self.__year_model = year_model
        self.__make = make
        self.__speed = 0

    def accelerate(self):
        self.__speed += 5

    def brake(self):
        self.__speed -= 5

    def get_speed(self):
        return self.__speed

# Create a Car object
my_car = Car(2020, "Toyota")

# Accelerate five times and display speed after each
print("Accelerating:")
for _ in range(5):
    my_car.accelerate()
    print(f"Current speed: {my_car.get_speed()}")

# Brake five times and display speed after each
print("\nBraking:")
for _ in range(5):
    my_car.brake()
    print(f"Current speed: {my_car.get_speed()}")