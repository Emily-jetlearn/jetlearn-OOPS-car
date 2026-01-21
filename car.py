class Car:
    def __init__(self,brand,model,fuel,colour):
        self.brand = brand
        self.model = model
        self.fuel = fuel
        self.colour = colour
    
    def getcolour(self):
        return self.colour
    
    def setcolour(self,new_colour):
        new_colour = input("enter new colour of car")
        self.colour = new_colour

    def showCar(self):
        print(f'{self.brand},{self.model},{self.fuel},{self.colour}')

car1 = Car("honda","civic","petrol","blue")
print(car1.showCar())
