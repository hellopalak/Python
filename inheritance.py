# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed

#     def display(self):
#         print(self.brand, self.speed)


# class ElectricCar(Car):

#     def __init__(self, brand, speed, battery):
#         super().__init__(brand, speed)
#         self.battery = battery
#     # method overriding 
#     def display(self):
#         super().display()
#         print("Battery:", self.battery)
        
# e1 = ElectricCar("Tesla", 200, 100)

# e1.display()

class Animal:
    def __init__ (self,name):
        self.name=name
        
    def sound(self):
        print("Animal makes a sound")
    
class Dog(Animal):
    def __init__ (self,name,breed):
        super().__init__(name)
        self.breed=breed
    def sound(self):
        print("Dog barks")
    def details(self):
        print ("Name:",self.name, "Breed:",self.breed)
        
d1=Dog("Tommy", "German Shepherd")
d1.sound()
d1.details()