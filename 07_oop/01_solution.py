class Car:      #----->class

    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.total_car += 1
   
    def get_brand(self):
        return self.__brand + " !"

    def full_name(self):
        return f"{self.__brand} {self.model}"

    
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
      super().__init__(brand, model)
      self.battery_size = battery_size


    def fuel_type(self):
        return "Petrol or Diesel"
    def general_description(self):
        return "Cars are means of trasport"
    
my_tesla = ElectricCar("Tesla", "Model S", "85kwh")
print(my_tesla.full_name())
print(my_tesla.get_brand())
print(my_tesla.fuel_type())

my_car= Car("Tata", "Safari")
#safariThree = Car("Tata", "Nexon")
#print(safari.fuel_type())
print(my_car.general_description())
#print(Car.total_car)

#my_car = Car("Toyota", "Corolla") #  ----> object
#print(my_car.brand)
#print(my_car.model)
#print(my_car.full_name())

#my_new_car = Car("TATA", "sAFari")
#print(my_new_car.model)