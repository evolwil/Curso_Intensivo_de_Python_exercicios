import car 
from electric_car import ElectricCar

my_new_car = car.Car('audi', 'a4', 2016)
print(my_new_car.get_descriptive_name())

'''
# Modificando o valor de um atributo diretamente
my_new_car.odometer_reading = 23
'''
my_new_car.update_odometer(23)
my_new_car.update_odometer(22)
my_new_car.read_odometer()


my_used_car = car.Car('subaru', 'outback', 2013)
print(my_used_car.get_descriptive_name())

my_used_car.update_odometer(23500)
my_used_car.read_odometer()

my_used_car.increment_odometer(100)
my_used_car.read_odometer()

my_beetle = car.Car('volkswagen', 'beetle', 2016)
print(my_beetle.get_descriptive_name())

my_tesla = ElectricCar('tesla', 'roadster', 2016)
print(my_tesla.get_descriptive_name())