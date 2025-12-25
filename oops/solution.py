class Car: # Class definition 
    def __init__(self, brand, model): # Constructor with parameters,  init is used to initialize object
        self.brand = brand  # Instance variable for brand
        self.model = model

    def full_name(self): # Method to return full name of the car 
        return f"{self.brand} {self.model}"


class ElectricCar(Car) : 
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model) # Call the constructor of the parent class
        self.battery_size =  battery_size


my_tesla = ElectricCar("Tesla", "Model S", "100 kWh") # Creating an object of the ElectricCar class
print(my_tesla.full_name()) # Output: Tesla Model S

my_car = Car("Toyota", "Corolla") # Creating an object of the Car class
print(my_car.brand) # Output: Toyota        print(my_car.model) # Output: Corolla
print(my_car.model) # Output: Corolla
print(my_car.full_name()) # Output: Toyota Corolla

my_car = Car("Tata", "Nexon")
print(my_car.brand) # Output: Tata
print(my_car.model) # Output: Nexon

        