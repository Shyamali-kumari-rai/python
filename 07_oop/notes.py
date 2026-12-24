class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


#method

    def full_name(self):
        return f"{self.brand} {self.model}"

my_car = Car("toyota", "Corolla")
print(my_car.full_name())


#INHERITANCE

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super(). __init__(brand, model)
        self.battery_size = battery_size
        my_tesla = ElecctricCar("TESLA","Model s", "85kwh")

# Encapsulation

def __init__(self, brand, model):
    self.__brand = brand

def get_brand(self):
    return self.__brand + " !"

print(my_car.get_brand())   # Toyota !


#POLYMORPHISM

class Car:
    def fuel_type(self):
        return "Petrol or Diesel"

class ElectricCar(Car):
    def fuel_type(self):
        return "Electric charge"

print(my_car.fuel_type())     # Petrol or Diesel
print(my_tesla.fuel_type())   # Electric charge

# Class Variables

class Car:
    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1

Car("Tata", "Safari")
Car("Tata", "Nexon")
print(Car.total_car)   # 2

#STATICMETHOD

@staticmethod
def general_description():
    return "Cars are means of transport"

print(Car.general_description())   # Cars are means of transport


#PROPERTY DECORATES

@property
def model(self):
    return self.__model

my_car = Car("Tata", "Safari")
print(my_car.model)   # Safari

#isinstance()

my_tesla = ElectricCar("Tesla", "Model S", "85kWh")
print(isinstance(my_tesla, Car))          # True
print(isinstance(my_tesla, ElectricCar))  # True

# MultipleInheritance

class Battery:
    def battery_info(self):
        return "this is battery"

class Engine:
    def engine_info(self):
        return "This is engine"

class ElectricCarTwo(Battery, Engine, Car):
    pass

my_new_tesla = ElectricCarTwo("Tesla", "Model S")
print(my_new_tesla.engine_info())    # This is engine
print(my_new_tesla.battery_info())   # this is battery