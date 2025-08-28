# Base class
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def introduce(self):
        print(f"This is a {self.year} {self.brand} {self.model}.")

    def drive(self):
        print(f"The {self.model} is driving smoothly.")

# Subclass: ElectricCar
class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_range):
        super().__init__(brand, model, year)
        self.battery_range = battery_range

    def drive(self):
        print(f"The electric {self.model} glides silently with a range of {self.battery_range} km 🔋.")

# Subclass: SportsCar
class SportsCar(Car):
    def __init__(self, brand, model, year, top_speed):
        super().__init__(brand, model, year)
        self.top_speed = top_speed

    def drive(self):
        print(f"The {self.model} roars down the road at {self.top_speed} km/h 🏎️!")

# Example usage
car1 = ElectricCar("Audi", "A6", 2023, 300)
car2 = SportsCar("Lamboghini", "Huracan", 2022, 600)

car1.introduce()
car1.drive()

car2.introduce()
car2.drive()
