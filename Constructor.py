class Car:
    
    # Constructor
    def __init__(self, name, model, speed):
        self.name = name
        self.model = model
        self.speed = speed
    def accelerate(self):
        self.speed += 5
        print("Accelerated! Current Speed:", self.speed)
    def brake(self):
        if self.speed - 5 < 0:
            self.speed = 0
        else:
            self.speed -= 5
        print("Braked! Current Speed:", self.speed)
    def getSpeed(self):
        print("Current Speed of", self.name, ":", self.speed)
car1 = Car("Honda", "City", 20)
car1.getSpeed()
car1.accelerate()
car1.accelerate()
car1.brake()
car1.brake()
car1.brake()
car1.getSpeed()