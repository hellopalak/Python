class Car:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
        
    def display(self):
        print ("The car barnd is ", self.brand)
        print ("The speed of the car is ", self.speed)
        
c1=Car("Toyota",80)
c2=Car("Audi",60)
c1.display()
c2.display()    